from __future__ import annotations

from typing import Any

import pandas as pd


def _normalized_direction(dataframe: pd.DataFrame) -> pd.Series:
    if "direction" not in dataframe.columns:
        return pd.Series("", index=dataframe.index, dtype="string")
    return dataframe["direction"].fillna("").astype(str).str.strip().str.lower()


def _normalized_category(dataframe: pd.DataFrame) -> pd.Series:
    if "category" not in dataframe.columns:
        return pd.Series("Uncategorized", index=dataframe.index, dtype="string")

    category = dataframe["category"].fillna("").astype(str).str.strip()
    return category.mask(category.eq(""), "Uncategorized")


def cashflow_summary(dataframe: pd.DataFrame) -> dict[str, Any]:
    """Return core income and expense totals based on direction and positive amounts."""
    directions = _normalized_direction(dataframe)
    income = dataframe.loc[directions.eq("inflow"), "amount"]
    expenses = dataframe.loc[directions.eq("outflow"), "amount"]

    total_income = float(income.sum())
    total_expenses = float(expenses.sum())

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "net_cashflow": total_income - total_expenses,
        "transaction_count": int(len(dataframe)),
        "income_transaction_count": int(len(income)),
        "expense_transaction_count": int(len(expenses)),
        "average_income_transaction": float(income.mean()) if not income.empty else 0.0,
        "average_expense_transaction": float(expenses.mean()) if not expenses.empty else 0.0,
    }


def monthly_cashflow(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Aggregate monthly income, expenses, net cashflow, and transaction counts."""
    if dataframe.empty:
        return pd.DataFrame(
            columns=["month", "income", "expenses", "net_cashflow", "transaction_count"]
        )

    working = dataframe.copy()
    working["month"] = pd.to_datetime(working["date"]).dt.strftime("%Y-%m")
    directions = _normalized_direction(working)

    monthly = (
        working.assign(
            income_amount=working["amount"].where(directions.eq("inflow"), 0.0),
            expense_amount=working["amount"].where(directions.eq("outflow"), 0.0),
        )
        .groupby("month", sort=True, as_index=False)
        .agg(
            income=("income_amount", "sum"),
            expenses=("expense_amount", "sum"),
            transaction_count=("month", "size"),
        )
    )
    monthly["net_cashflow"] = monthly["income"] - monthly["expenses"]

    return monthly[
        ["month", "income", "expenses", "net_cashflow", "transaction_count"]
    ].sort_values("month", ascending=True, kind="mergesort", ignore_index=True)


def business_line_summary(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Return income, expenses, and net contribution by business line."""
    if dataframe.empty:
        return pd.DataFrame(
            columns=[
                "business_line",
                "income",
                "expenses",
                "net_contribution",
                "transaction_count",
                "share_of_income_percent",
                "share_of_expenses_percent",
            ]
        )

    directions = _normalized_direction(dataframe)
    working = dataframe.assign(
        income_amount=dataframe["amount"].where(directions.eq("inflow"), 0.0),
        expense_amount=dataframe["amount"].where(directions.eq("outflow"), 0.0),
    )

    summary = (
        working.groupby("business_line", as_index=False)
        .agg(
            income=("income_amount", "sum"),
            expenses=("expense_amount", "sum"),
            transaction_count=("business_line", "size"),
        )
        .sort_values("business_line", ascending=True, kind="mergesort", ignore_index=True)
    )
    total_income = float(summary["income"].sum())
    total_expenses = float(summary["expenses"].sum())
    summary["net_contribution"] = summary["income"] - summary["expenses"]
    summary["share_of_income_percent"] = (
        summary["income"] / total_income * 100 if total_income else 0.0
    )
    summary["share_of_expenses_percent"] = (
        summary["expenses"] / total_expenses * 100 if total_expenses else 0.0
    )

    return summary[
        [
            "business_line",
            "income",
            "expenses",
            "net_contribution",
            "transaction_count",
            "share_of_income_percent",
            "share_of_expenses_percent",
        ]
    ].sort_values("net_contribution", ascending=False, kind="mergesort", ignore_index=True)


def monthly_business_line_cashflow(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Return monthly income, expenses, and net contribution by business line."""
    if dataframe.empty:
        return pd.DataFrame(
            columns=[
                "month",
                "business_line",
                "income",
                "expenses",
                "net_contribution",
                "transaction_count",
            ]
        )

    directions = _normalized_direction(dataframe)
    working = dataframe.assign(
        month=pd.to_datetime(dataframe["date"]).dt.strftime("%Y-%m"),
        income_amount=dataframe["amount"].where(directions.eq("inflow"), 0.0),
        expense_amount=dataframe["amount"].where(directions.eq("outflow"), 0.0),
    )

    monthly = (
        working.groupby(["month", "business_line"], as_index=False)
        .agg(
            income=("income_amount", "sum"),
            expenses=("expense_amount", "sum"),
            transaction_count=("business_line", "size"),
        )
        .sort_values(
            ["month", "business_line"],
            ascending=[True, True],
            kind="mergesort",
            ignore_index=True,
        )
    )
    monthly["net_contribution"] = monthly["income"] - monthly["expenses"]
    return monthly[
        [
            "month",
            "business_line",
            "income",
            "expenses",
            "net_contribution",
            "transaction_count",
        ]
    ]


def month_over_month_cashflow(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Return monthly cashflow with absolute month-over-month changes."""
    monthly = monthly_cashflow(dataframe).copy()

    if monthly.empty:
        return pd.DataFrame(
            columns=[
                "month",
                "income",
                "expenses",
                "net_cashflow",
                "income_change",
                "expenses_change",
                "net_cashflow_change",
            ]
        )

    monthly["income_change"] = monthly["income"].diff().fillna(0.0)
    monthly["expenses_change"] = monthly["expenses"].diff().fillna(0.0)
    monthly["net_cashflow_change"] = monthly["net_cashflow"].diff().fillna(0.0)
    return monthly[
        [
            "month",
            "income",
            "expenses",
            "net_cashflow",
            "income_change",
            "expenses_change",
            "net_cashflow_change",
        ]
    ]


def seasonal_pattern_summary(dataframe: pd.DataFrame) -> dict[str, str | float | None]:
    """Return simple deterministic month and business-line trend highlights."""
    monthly = monthly_cashflow(dataframe)
    business_lines = business_line_summary(dataframe)
    monthly_lines = monthly_business_line_cashflow(dataframe)

    def _month_for_extreme(frame: pd.DataFrame, column: str, ascending: bool) -> str | None:
        if frame.empty:
            return None
        return (
            frame.sort_values([column, "month"], ascending=[ascending, True], kind="mergesort")
            .iloc[0]["month"]
        )

    def _business_line_for_extreme(column: str) -> str | None:
        if business_lines.empty:
            return None
        return (
            business_lines.sort_values(
                [column, "business_line"], ascending=[False, True], kind="mergesort"
            )
            .iloc[0]["business_line"]
        )

    seasonal_products = monthly_lines.loc[
        monthly_lines["business_line"].eq("seasonal_products")
    ].copy()
    if seasonal_products.empty:
        seasonal_peak_month = None
        seasonal_peak_income = None
    else:
        seasonal_peak = seasonal_products.sort_values(
            ["income", "month"], ascending=[False, True], kind="mergesort"
        ).iloc[0]
        seasonal_peak_month = seasonal_peak["month"]
        seasonal_peak_income = float(seasonal_peak["income"])

    return {
        "strongest_income_month": _month_for_extreme(monthly, "income", ascending=False),
        "weakest_income_month": _month_for_extreme(monthly, "income", ascending=True),
        "strongest_net_cashflow_month": _month_for_extreme(
            monthly, "net_cashflow", ascending=False
        ),
        "weakest_net_cashflow_month": _month_for_extreme(
            monthly, "net_cashflow", ascending=True
        ),
        "top_business_line_by_income": _business_line_for_extreme("income"),
        "top_business_line_by_net_contribution": _business_line_for_extreme(
            "net_contribution"
        ),
        "seasonal_products_peak_month": seasonal_peak_month,
        "seasonal_products_peak_income": seasonal_peak_income,
    }


def expense_breakdown(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Return expense totals and shares by category."""
    directions = _normalized_direction(dataframe)
    expenses = dataframe.loc[directions.eq("outflow")].copy()

    if expenses.empty:
        return pd.DataFrame(
            columns=[
                "category",
                "total_expenses",
                "share_of_expenses_percent",
                "transaction_count",
            ]
        )

    expenses["category"] = _normalized_category(expenses)
    total_expenses = float(expenses["amount"].sum())

    breakdown = (
        expenses.groupby("category", as_index=False)
        .agg(total_expenses=("amount", "sum"), transaction_count=("amount", "size"))
        .sort_values("total_expenses", ascending=False, kind="mergesort", ignore_index=True)
    )
    breakdown["share_of_expenses_percent"] = (
        breakdown["total_expenses"] / total_expenses * 100
    )
    return breakdown[
        ["category", "total_expenses", "share_of_expenses_percent", "transaction_count"]
    ]


def revenue_sources(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Return revenue totals and shares by inflow counterparty."""
    directions = _normalized_direction(dataframe)
    revenue = dataframe.loc[directions.eq("inflow")].copy()

    if revenue.empty:
        return pd.DataFrame(
            columns=[
                "counterparty",
                "total_income",
                "share_of_income_percent",
                "transaction_count",
            ]
        )

    total_income = float(revenue["amount"].sum())
    sources = (
        revenue.groupby("counterparty", as_index=False)
        .agg(total_income=("amount", "sum"), transaction_count=("amount", "size"))
        .sort_values("total_income", ascending=False, kind="mergesort", ignore_index=True)
    )
    sources["share_of_income_percent"] = sources["total_income"] / total_income * 100
    return sources[
        ["counterparty", "total_income", "share_of_income_percent", "transaction_count"]
    ]


def vendor_concentration(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Return expense totals and shares by outflow counterparty."""
    directions = _normalized_direction(dataframe)
    vendors = dataframe.loc[directions.eq("outflow")].copy()

    if vendors.empty:
        return pd.DataFrame(
            columns=[
                "counterparty",
                "total_expenses",
                "share_of_expenses_percent",
                "transaction_count",
            ]
        )

    total_expenses = float(vendors["amount"].sum())
    concentration = (
        vendors.groupby("counterparty", as_index=False)
        .agg(total_expenses=("amount", "sum"), transaction_count=("amount", "size"))
        .sort_values("total_expenses", ascending=False, kind="mergesort", ignore_index=True)
    )
    concentration["share_of_expenses_percent"] = (
        concentration["total_expenses"] / total_expenses * 100
    )
    return concentration[
        [
            "counterparty",
            "total_expenses",
            "share_of_expenses_percent",
            "transaction_count",
        ]
    ]
