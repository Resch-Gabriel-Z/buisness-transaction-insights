from __future__ import annotations

from collections import defaultdict

import pandas as pd


CORE_COLUMNS = [
    "transaction_id",
    "date",
    "counterparty",
    "amount",
    "direction",
    "category",
    "business_line",
]

SEASONAL_COLUMNS = ["customer_segment", "product_or_service", "units"]


def _add_note(
    notes: list[dict[str, object]],
    *,
    severity: str,
    check: str,
    message: str,
    affected_rows: int,
) -> None:
    notes.append(
        {
            "severity": severity,
            "check": check,
            "message": message,
            "affected_rows": int(affected_rows),
        }
    )


def _normalized_text(dataframe: pd.DataFrame, column: str) -> pd.Series:
    return dataframe[column].fillna("").astype(str).str.strip()


def _missing_or_blank_count(dataframe: pd.DataFrame, column: str) -> int:
    if column not in dataframe.columns:
        return 0
    if column == "date" and pd.api.types.is_datetime64_any_dtype(dataframe[column]):
        return int(dataframe[column].isna().sum())
    return int(_normalized_text(dataframe, column).eq("").sum())


def _case_whitespace_variants(values: pd.Series) -> list[tuple[str, int]]:
    non_blank = values.fillna("").astype(str)
    canonical_to_originals: dict[str, set[str]] = defaultdict(set)
    for raw in non_blank:
        stripped = raw.strip()
        if not stripped:
            continue
        canonical_to_originals[stripped.lower()].add(stripped)

    variants: list[tuple[str, int]] = []
    for canonical, originals in canonical_to_originals.items():
        if len(originals) > 1:
            variants.append((canonical, len(originals)))
    return variants


def data_quality_notes(dataframe: pd.DataFrame) -> list[dict[str, object]]:
    """Return lightweight data quality notes that may affect interpretation."""
    notes: list[dict[str, object]] = []

    missing_core = [column for column in CORE_COLUMNS if column not in dataframe.columns]
    if missing_core:
        _add_note(
            notes,
            severity="high",
            check="missing_core_columns",
            message=(
                "Missing core columns may affect cashflow, breakdown, and summary analysis: "
                + ", ".join(missing_core)
            ),
            affected_rows=len(missing_core),
        )

    missing_seasonal = [column for column in SEASONAL_COLUMNS if column not in dataframe.columns]
    if missing_seasonal:
        _add_note(
            notes,
            severity="medium",
            check="missing_seasonal_columns",
            message=(
                "Missing seasonal or product analysis columns may weaken segment, product, or unit summaries: "
                + ", ".join(missing_seasonal)
            ),
            affected_rows=len(missing_seasonal),
        )

    if "transaction_id" in dataframe.columns:
        duplicate_count = int(dataframe["transaction_id"].duplicated(keep=False).sum())
        if duplicate_count:
            _add_note(
                notes,
                severity="high" if duplicate_count >= 5 else "medium",
                check="duplicate_transaction_id",
                message=(
                    "Duplicate transaction IDs may inflate totals or distort transaction counts and may be worth reviewing."
                ),
                affected_rows=duplicate_count,
            )

    for column in ["date", "counterparty", "direction", "business_line"]:
        blank_count = _missing_or_blank_count(dataframe, column)
        if blank_count:
            _add_note(
                notes,
                severity="medium",
                check=f"missing_{column}",
                message=f"Missing or blank `{column}` values may affect interpretation and may be worth reviewing.",
                affected_rows=blank_count,
            )

    if "date" in dataframe.columns and pd.api.types.is_datetime64_any_dtype(dataframe["date"]):
        unparsed_dates = int(dataframe["date"].isna().sum())
        if unparsed_dates:
            _add_note(
                notes,
                severity="high",
                check="unparsed_date",
                message=(
                    "Some dates could not be parsed. Monthly trend and seasonal analysis may be affected."
                ),
                affected_rows=unparsed_dates,
            )

    category_blank_count = _missing_or_blank_count(dataframe, "category")
    if category_blank_count:
        _add_note(
            notes,
            severity="medium",
            check="missing_category",
            message=(
                "Missing or blank `category` values may affect category breakdowns and large-transaction grouping."
            ),
            affected_rows=category_blank_count,
        )

    if "amount" in dataframe.columns:
        numeric_amount = pd.to_numeric(dataframe["amount"], errors="coerce")
        non_numeric_or_missing = int(numeric_amount.isna().sum())
        if non_numeric_or_missing:
            _add_note(
                notes,
                severity="high",
                check="non_numeric_or_missing_amount",
                message="Missing or non-numeric `amount` values may make totals and cashflow calculations misleading.",
                affected_rows=non_numeric_or_missing,
            )

        negative_amounts = int((numeric_amount.dropna() < 0).sum())
        if negative_amounts:
            _add_note(
                notes,
                severity="high",
                check="negative_amount",
                message=(
                    "Negative `amount` values conflict with the project convention that direction determines income or expense."
                ),
                affected_rows=negative_amounts,
            )

        zero_amounts = int((numeric_amount.dropna() == 0).sum())
        if zero_amounts:
            _add_note(
                notes,
                severity="low",
                check="zero_amount",
                message="Zero `amount` values are not necessarily wrong, but they may be worth reviewing.",
                affected_rows=zero_amounts,
            )

    if "direction" in dataframe.columns:
        direction_values = _normalized_text(dataframe, "direction").str.lower()
        invalid_direction_mask = direction_values.ne("") & ~direction_values.isin(
            ["inflow", "outflow"]
        )
        invalid_direction_count = int(invalid_direction_mask.sum())
        if invalid_direction_count:
            _add_note(
                notes,
                severity="high",
                check="invalid_direction_value",
                message=(
                    "Direction values other than `inflow` or `outflow` may make cashflow calculations misleading."
                ),
                affected_rows=invalid_direction_count,
            )

    if "currency" in dataframe.columns:
        currencies = _normalized_text(dataframe, "currency")
        unique_currencies = sorted(currency for currency in currencies.unique().tolist() if currency)
        if len(unique_currencies) > 1:
            _add_note(
                notes,
                severity="high",
                check="mixed_currency",
                message=(
                    "Multiple currencies are present and values are summed without currency conversion."
                ),
                affected_rows=len(unique_currencies),
            )
    else:
        _add_note(
            notes,
            severity="medium",
            check="missing_currency_column",
            message="No `currency` column is present, so totals have no explicit currency context.",
            affected_rows=0,
        )

    for column, severity in [
        ("business_line", "medium"),
        ("product_or_service", "medium"),
        ("customer_segment", "low"),
    ]:
        if column in dataframe.columns:
            variants = _case_whitespace_variants(dataframe[column])
            if variants:
                _add_note(
                    notes,
                    severity=severity,
                    check=f"inconsistent_{column}_naming",
                    message=(
                        f"`{column}` contains values that differ only by case or whitespace, which may affect grouping."
                    ),
                    affected_rows=sum(count for _, count in variants),
                )

    seasonal_mask = (
        dataframe["business_line"].fillna("").astype(str).str.strip().eq("seasonal_products")
        if "business_line" in dataframe.columns
        else pd.Series(False, index=dataframe.index)
    )
    seasonal_inflow_mask = seasonal_mask & (
        dataframe["direction"].fillna("").astype(str).str.strip().str.lower().eq("inflow")
        if "direction" in dataframe.columns
        else pd.Series(False, index=dataframe.index)
    )
    seasonal_inflows = dataframe.loc[seasonal_inflow_mask].copy()

    if not seasonal_inflows.empty:
        missing_product = _missing_or_blank_count(seasonal_inflows, "product_or_service")
        if missing_product:
            _add_note(
                notes,
                severity="medium",
                check="missing_seasonal_product_or_service",
                message=(
                    "Seasonal inflows with missing `product_or_service` values may affect product mix interpretation."
                ),
                affected_rows=missing_product,
            )

        missing_segment = _missing_or_blank_count(seasonal_inflows, "customer_segment")
        if missing_segment:
            _add_note(
                notes,
                severity="medium",
                check="missing_seasonal_customer_segment",
                message=(
                    "Seasonal inflows with missing `customer_segment` values may affect segment summaries."
                ),
                affected_rows=missing_segment,
            )

        if "units" not in seasonal_inflows.columns:
            _add_note(
                notes,
                severity="medium",
                check="missing_seasonal_units_column",
                message=(
                    "The `units` column is missing, so seasonal unit-based interpretation may be weaker."
                ),
                affected_rows=0,
            )
        else:
            units = pd.to_numeric(seasonal_inflows["units"], errors="coerce")
            missing_units = int(units.isna().sum())
            zero_units = int((units.fillna(0) == 0).sum())

            if missing_units:
                _add_note(
                    notes,
                    severity="medium",
                    check="missing_seasonal_units",
                    message=(
                        "Seasonal inflows with missing `units` values may affect unit-based interpretation."
                    ),
                    affected_rows=missing_units,
                )
            if zero_units:
                _add_note(
                    notes,
                    severity="medium",
                    check="zero_seasonal_units",
                    message=(
                        "Seasonal inflows with zero `units` values may affect unit-based interpretation."
                    ),
                    affected_rows=zero_units,
                )

    return notes
