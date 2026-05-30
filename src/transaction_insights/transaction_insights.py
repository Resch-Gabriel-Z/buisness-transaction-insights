from __future__ import annotations

import pandas as pd


def _normalized_direction(dataframe: pd.DataFrame) -> pd.Series:
    if "direction" not in dataframe.columns:
        return pd.Series("", index=dataframe.index, dtype="string")
    return dataframe["direction"].fillna("").astype(str).str.strip().str.lower()


def _normalized_text(dataframe: pd.DataFrame, column: str, fallback: str) -> pd.Series:
    if column not in dataframe.columns:
        return pd.Series(fallback, index=dataframe.index, dtype="string")
    values = dataframe[column].fillna("").astype(str).str.strip()
    return values.mask(values.eq(""), fallback)


def likely_recurring_payments(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Return likely recurring outflow groups based on repeated monthly activity."""
    directions = _normalized_direction(dataframe)
    expenses = dataframe.loc[directions.eq("outflow")].copy()

    if expenses.empty:
        return pd.DataFrame(
            columns=[
                "counterparty",
                "category",
                "business_line",
                "month_count",
                "transaction_count",
                "average_amount",
                "min_amount",
                "max_amount",
                "amount_range",
                "first_month",
                "last_month",
            ]
        )

    expenses["month"] = pd.to_datetime(expenses["date"]).dt.strftime("%Y-%m")
    expenses["category"] = _normalized_text(expenses, "category", "Uncategorized")
    expenses["business_line"] = _normalized_text(expenses, "business_line", "Unknown")

    recurring = (
        expenses.groupby(["counterparty", "category", "business_line"], as_index=False)
        .agg(
            month_count=("month", "nunique"),
            transaction_count=("amount", "size"),
            average_amount=("amount", "mean"),
            min_amount=("amount", "min"),
            max_amount=("amount", "max"),
            first_month=("month", "min"),
            last_month=("month", "max"),
        )
    )
    recurring = recurring.loc[recurring["month_count"] >= 3].copy()
    if recurring.empty:
        return recurring.assign(amount_range=pd.Series(dtype=float))[
            [
                "counterparty",
                "category",
                "business_line",
                "month_count",
                "transaction_count",
                "average_amount",
                "min_amount",
                "max_amount",
                "amount_range",
                "first_month",
                "last_month",
            ]
        ]

    recurring["amount_range"] = recurring["max_amount"] - recurring["min_amount"]
    return recurring[
        [
            "counterparty",
            "category",
            "business_line",
            "month_count",
            "transaction_count",
            "average_amount",
            "min_amount",
            "max_amount",
            "amount_range",
            "first_month",
            "last_month",
        ]
    ].sort_values(
        ["month_count", "average_amount", "counterparty"],
        ascending=[False, False, True],
        kind="mergesort",
        ignore_index=True,
    )


def large_transaction_candidates(
    dataframe: pd.DataFrame, iqr_factor: float = 1.5
) -> pd.DataFrame:
    """Return deterministic large-transaction review candidates using IQR thresholds."""
    if dataframe.empty:
        return pd.DataFrame(
            columns=[
                "transaction_id",
                "date",
                "direction",
                "counterparty",
                "category",
                "business_line",
                "amount",
                "group_threshold",
                "reason",
            ]
        )

    working = dataframe.copy()
    working["direction"] = _normalized_direction(working)
    working["category"] = _normalized_text(working, "category", "Uncategorized")
    candidate_frames: list[pd.DataFrame] = []

    for (_, _), group in working.groupby(["direction", "category"], sort=True):
        if len(group) < 4:
            continue

        q1 = float(group["amount"].quantile(0.25))
        q3 = float(group["amount"].quantile(0.75))
        iqr = q3 - q1
        threshold = q3 + iqr_factor * iqr

        flagged = group.loc[group["amount"] > threshold].copy()
        if flagged.empty:
            continue

        flagged["group_threshold"] = threshold
        flagged["reason"] = (
            "Amount is high compared with other transactions in the same "
            "direction/category group."
        )
        candidate_frames.append(flagged)

    if not candidate_frames:
        return pd.DataFrame(
            columns=[
                "transaction_id",
                "date",
                "direction",
                "counterparty",
                "category",
                "business_line",
                "amount",
                "group_threshold",
                "reason",
            ]
        )

    candidates = pd.concat(candidate_frames, ignore_index=True)
    return candidates[
        [
            "transaction_id",
            "date",
            "direction",
            "counterparty",
            "category",
            "business_line",
            "amount",
            "group_threshold",
            "reason",
        ]
    ].sort_values(
        ["amount", "date", "transaction_id"],
        ascending=[False, True, True],
        kind="mergesort",
        ignore_index=True,
    )


def revenue_concentration_notes(dataframe: pd.DataFrame) -> list[str]:
    """Return deterministic descriptive notes about inflow concentration."""
    directions = _normalized_direction(dataframe)
    revenue = dataframe.loc[directions.eq("inflow")].copy()
    if revenue.empty:
        return []

    total_income = float(revenue["amount"].sum())
    by_counterparty = (
        revenue.groupby("counterparty", as_index=False)
        .agg(total_income=("amount", "sum"))
        .sort_values("total_income", ascending=False, kind="mergesort", ignore_index=True)
    )
    top1 = float(by_counterparty.iloc[0]["total_income"])
    top1_name = str(by_counterparty.iloc[0]["counterparty"])
    top1_share = top1 / total_income * 100 if total_income else 0.0
    top3_share = (
        float(by_counterparty.head(3)["total_income"].sum()) / total_income * 100
        if total_income
        else 0.0
    )

    notes = [
        f"Top counterparty `{top1_name}` represents {top1_share:.2f}% of total income.",
        f"Top 3 counterparties represent {top3_share:.2f}% of total income.",
    ]
    if top1_share >= 40:
        notes.append(
            "Income is concentrated in a single counterparty. This may be worth reviewing."
        )
    if top3_share >= 60:
        notes.append(
            "Income is concentrated in a small number of counterparties. This may be worth reviewing."
        )
    return notes


def vendor_concentration_notes(dataframe: pd.DataFrame) -> list[str]:
    """Return deterministic descriptive notes about expense concentration."""
    directions = _normalized_direction(dataframe)
    expenses = dataframe.loc[directions.eq("outflow")].copy()
    if expenses.empty:
        return []

    total_expenses = float(expenses["amount"].sum())
    by_counterparty = (
        expenses.groupby("counterparty", as_index=False)
        .agg(total_expenses=("amount", "sum"))
        .sort_values("total_expenses", ascending=False, kind="mergesort", ignore_index=True)
    )
    top1 = float(by_counterparty.iloc[0]["total_expenses"])
    top1_name = str(by_counterparty.iloc[0]["counterparty"])
    top1_share = top1 / total_expenses * 100 if total_expenses else 0.0
    top3_share = (
        float(by_counterparty.head(3)["total_expenses"].sum()) / total_expenses * 100
        if total_expenses
        else 0.0
    )

    notes = [
        f"Top vendor `{top1_name}` represents {top1_share:.2f}% of total expenses.",
        f"Top 3 vendors represent {top3_share:.2f}% of total expenses.",
    ]
    if top1_share >= 40:
        notes.append(
            "Expenses are concentrated in one vendor. This may reflect normal supplier structure or a dependency worth reviewing."
        )
    if top3_share >= 60:
        notes.append(
            "Expenses are concentrated in a small number of vendors. This may reflect normal supplier structure or a dependency worth reviewing."
        )
    return notes
