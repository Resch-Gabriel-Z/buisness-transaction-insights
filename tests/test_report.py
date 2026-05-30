from pathlib import Path

from transaction_insights.loader import load_transactions
from transaction_insights.report import generate_basic_report, save_report


def test_generate_basic_report_includes_expected_sections() -> None:
    dataframe = load_transactions("examples/transactions.csv")

    report = generate_basic_report(dataframe, "examples/transactions.csv")

    assert "# Business Transaction Insight Report" in report
    assert "## Overview" in report
    assert "## Columns" in report
    assert "## Date Range" in report
    assert "## Cashflow Summary" in report
    assert "## Monthly Cashflow" in report
    assert "## Month-over-Month Changes" in report
    assert "## Business Line Summary" in report
    assert "## Monthly Business Line Cashflow" in report
    assert "## Seasonal Pattern Summary" in report
    assert "## Expense Breakdown" in report
    assert "## Revenue Sources" in report
    assert "## Vendor Concentration" in report


def test_generate_basic_report_includes_row_count_and_totals() -> None:
    dataframe = load_transactions("examples/transactions.csv")

    report = generate_basic_report(dataframe, "examples/transactions.csv")

    assert "- Number of rows: 80" in report
    assert "- Total income: 103,241.85" in report
    assert "- Total expenses: 51,598.75" in report
    assert "- Net cashflow: 51,643.10" in report
    assert "- Transaction count: 80" in report
    assert "- Income transaction count: 29" in report
    assert "- Expense transaction count: 51" in report
    assert "| month | income | expenses | net_cashflow | transaction_count |" in report
    assert "| month | income | expenses | net_cashflow | income_change | expenses_change | net_cashflow_change |" in report
    assert "| 2025-07 | 16,200.00 | 8,116.75 | 8,083.25 | 1,500.00 | 776.65 | 723.35 |" in report
    assert "| advisory | 29,200.00 | 0.00 | 29,200.00 | 9 | 28.28% | 0.00% |" in report
    assert "| 2025-07 | seasonal_products | 13,000.00 | 6,620.00 | 6,380.00 | 6 |" in report
    assert "- Seasonal products peak month: 2025-07" in report
    assert "- Seasonal products peak income: 13,000.00" in report
    assert "| Uncategorized | 189.60 | 0.37% | 1 |" in report
    assert "| Stripe | 30,541.85 | 29.58% | 8 |" in report
    assert "| Local Supplier | 30,645.25 | 59.39% | 14 |" in report


def test_save_report_creates_output_directory(tmp_path: Path) -> None:
    output_path = tmp_path / "nested" / "report.md"

    saved_path = save_report("# Sample Report\n", output_path)

    assert saved_path == output_path
    assert output_path.exists()
    assert output_path.read_text(encoding="utf-8") == "# Sample Report\n"
