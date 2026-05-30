from __future__ import annotations

from pathlib import Path

import pandas as pd

from .analysis import (
    business_line_summary,
    cashflow_summary,
    early_seasonal_demand_summary,
    expense_breakdown,
    month_over_month_cashflow,
    monthly_cashflow,
    monthly_business_line_cashflow,
    revenue_sources,
    seasonal_demand_by_month,
    seasonal_product_summary,
    seasonal_pattern_summary,
    seasonal_segment_summary,
    vendor_concentration,
)
from .data_quality import data_quality_notes
from .transaction_insights import (
    large_transaction_candidates,
    likely_recurring_payments,
    revenue_concentration_notes,
    vendor_concentration_notes,
)


def _format_currency(value: float) -> str:
    return f"{value:,.2f}"


def _format_percent(value: float) -> str:
    return f"{value:.2f}%"


def _format_markdown_table(dataframe: pd.DataFrame) -> list[str]:
    if dataframe.empty:
        return ["No data available."]

    display = dataframe.copy()
    for column in display.columns:
        if pd.api.types.is_float_dtype(display[column]):
            if "percent" in column:
                display[column] = display[column].map(_format_percent)
            else:
                display[column] = display[column].map(_format_currency)
        else:
            display[column] = display[column].astype(str)

    header = "| " + " | ".join(display.columns) + " |"
    separator = "| " + " | ".join(["---"] * len(display.columns)) + " |"
    rows = [
        "| " + " | ".join(row) + " |"
        for row in display.itertuples(index=False, name=None)
    ]
    return [header, separator, *rows]


def _format_notes(notes: list[str], empty_message: str) -> list[str]:
    if not notes:
        return [empty_message]
    return [f"- {note}" for note in notes]


def _format_summary_value(key: str, value: object) -> str:
    if value is None:
        return "None"
    if isinstance(value, float):
        if "percent" in key:
            return _format_percent(value)
        if "income" in key or "cashflow" in key or "contribution" in key:
            return _format_currency(value)
        if value.is_integer():
            return str(int(value))
    return str(value)


def generate_basic_report(dataframe: pd.DataFrame, source_path: str | Path) -> str:
    """Generate a simple Markdown report from transaction data."""
    source = Path(source_path)
    row_count, column_count = dataframe.shape
    column_names = ", ".join(dataframe.columns.tolist())
    summary = cashflow_summary(dataframe)
    quality_notes = pd.DataFrame(data_quality_notes(dataframe))
    monthly = monthly_cashflow(dataframe)
    monthly_changes = month_over_month_cashflow(dataframe)
    business_lines = business_line_summary(dataframe)
    monthly_business_lines = monthly_business_line_cashflow(dataframe)
    seasonal_summary = seasonal_pattern_summary(dataframe)
    seasonal_monthly = seasonal_demand_by_month(dataframe)
    seasonal_segments = seasonal_segment_summary(dataframe)
    seasonal_products = seasonal_product_summary(dataframe)
    early_demand = early_seasonal_demand_summary(dataframe)
    expenses = expense_breakdown(dataframe)
    revenue = revenue_sources(dataframe)
    vendors = vendor_concentration(dataframe)
    recurring_payments = likely_recurring_payments(dataframe)
    large_candidates = large_transaction_candidates(dataframe)
    revenue_notes = revenue_concentration_notes(dataframe)
    vendor_notes = vendor_concentration_notes(dataframe)

    if "date" in dataframe.columns and not dataframe.empty:
        earliest_date = dataframe["date"].min()
        latest_date = dataframe["date"].max()
        earliest_date_text = earliest_date.strftime("%Y-%m-%d")
        latest_date_text = latest_date.strftime("%Y-%m-%d")
    else:
        earliest_date_text = "N/A"
        latest_date_text = "N/A"
    lines = [
        "# Business Transaction Insight Report",
        "",
        "## Overview",
        f"- Dataset filename: `{source.name}`",
        f"- Number of rows: {row_count}",
        f"- Number of columns: {column_count}",
        "",
        "## Columns",
        f"- Column names: {column_names}",
        "",
        "## Date Range",
        f"- Earliest date: {earliest_date_text}",
        f"- Latest date: {latest_date_text}",
        "",
        "## Data Quality Notes",
        *(
            _format_markdown_table(quality_notes[["severity", "check", "affected_rows", "message"]])
            if not quality_notes.empty
            else ["No data quality notes detected."]
        ),
        "",
        "## Cashflow Summary",
        f"- Total income: {_format_currency(summary['total_income'])}",
        f"- Total expenses: {_format_currency(summary['total_expenses'])}",
        f"- Net cashflow: {_format_currency(summary['net_cashflow'])}",
        f"- Transaction count: {summary['transaction_count']}",
        f"- Income transaction count: {summary['income_transaction_count']}",
        f"- Expense transaction count: {summary['expense_transaction_count']}",
        f"- Average income transaction: {_format_currency(summary['average_income_transaction'])}",
        f"- Average expense transaction: {_format_currency(summary['average_expense_transaction'])}",
        "",
        "## Monthly Cashflow",
        *_format_markdown_table(monthly),
        "",
        "## Month-over-Month Changes",
        *_format_markdown_table(monthly_changes),
        "",
        "## Business Line Summary",
        *_format_markdown_table(business_lines),
        "",
        "## Monthly Business Line Cashflow",
        *_format_markdown_table(monthly_business_lines),
        "",
        "## Seasonal Pattern Summary",
        *[
            f"- {key.replace('_', ' ').capitalize()}: {_format_summary_value(key, value)}"
            for key, value in seasonal_summary.items()
        ],
        "",
        "## Seasonal Demand by Month",
        *_format_markdown_table(seasonal_monthly),
        "",
        "## Seasonal Customer Segments",
        *_format_markdown_table(seasonal_segments),
        "",
        "## Seasonal Product Mix",
        *_format_markdown_table(seasonal_products),
        "",
        "## Early Seasonal Demand Signals",
        *[
            f"- {key.replace('_', ' ').capitalize()}: {_format_summary_value(key, value)}"
            for key, value in early_demand.items()
        ],
        "",
        "## Expense Breakdown",
        *_format_markdown_table(expenses),
        "",
        "## Revenue Sources",
        *_format_markdown_table(revenue),
        "",
        "## Vendor Concentration",
        *_format_markdown_table(vendors),
        "",
        "## Likely Recurring Payments",
        *(
            _format_markdown_table(recurring_payments)
            if not recurring_payments.empty
            else ["No likely recurring payments detected."]
        ),
        "",
        "## Large Transaction Candidates",
        *(
            _format_markdown_table(large_candidates)
            if not large_candidates.empty
            else ["No large transaction candidates detected."]
        ),
        "",
        "## Revenue Concentration Notes",
        *_format_notes(revenue_notes, "No revenue concentration notes."),
        "",
        "## Vendor Concentration Notes",
        *_format_notes(vendor_notes, "No vendor concentration notes."),
        "",
    ]
    return "\n".join(lines)


def save_report(report: str, output_path: str | Path) -> Path:
    """Write the report to disk, creating the parent directory when needed."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report, encoding="utf-8")
    return path
