from __future__ import annotations

from pathlib import Path

import pandas as pd


def generate_basic_report(dataframe: pd.DataFrame, source_path: str | Path) -> str:
    """Generate a simple Markdown report from transaction data."""
    source = Path(source_path)
    row_count, column_count = dataframe.shape
    column_names = ", ".join(dataframe.columns.tolist())

    if "date" in dataframe.columns and not dataframe.empty:
        earliest_date = dataframe["date"].min()
        latest_date = dataframe["date"].max()
        earliest_date_text = earliest_date.strftime("%Y-%m-%d")
        latest_date_text = latest_date.strftime("%Y-%m-%d")
    else:
        earliest_date_text = "N/A"
        latest_date_text = "N/A"

    amounts = dataframe["amount"] if "amount" in dataframe.columns else pd.Series(dtype=float)
    directions = dataframe["direction"].astype(str).str.lower() if "direction" in dataframe.columns else pd.Series(dtype=str)

    total_income = amounts[directions.eq("inflow")].sum()
    total_expenses = amounts[directions.eq("outflow")].sum()
    net_cashflow = total_income - total_expenses

    return "\n".join(
        [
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
            "## Basic Totals",
            f"- Total income: {total_income:,.2f}",
            f"- Total expenses: {total_expenses:,.2f}",
            f"- Net cashflow: {net_cashflow:,.2f}",
            "",
        ]
    )


def save_report(report: str, output_path: str | Path) -> Path:
    """Write the report to disk, creating the parent directory when needed."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report, encoding="utf-8")
    return path
