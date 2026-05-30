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
    assert "## Data Quality Notes" in report
    assert "## Cashflow Summary" in report
    assert "## Monthly Cashflow" in report
    assert "## Month-over-Month Changes" in report
    assert "## Business Line Summary" in report
    assert "## Monthly Business Line Cashflow" in report
    assert "## Seasonal Pattern Summary" in report
    assert "## Seasonal Demand by Month" in report
    assert "## Seasonal Customer Segments" in report
    assert "## Seasonal Product Mix" in report
    assert "## Early Seasonal Demand Signals" in report
    assert "## Expense Breakdown" in report
    assert "## Revenue Sources" in report
    assert "## Vendor Concentration" in report
    assert "## Likely Recurring Payments" in report
    assert "## Large Transaction Candidates" in report
    assert "## Revenue Concentration Notes" in report
    assert "## Vendor Concentration Notes" in report


def test_generate_basic_report_includes_row_count_and_totals() -> None:
    dataframe = load_transactions("examples/transactions.csv")

    report = generate_basic_report(dataframe, "examples/transactions.csv")

    assert "- Number of rows: 492" in report
    assert "- Total income: 503,814.49" in report
    assert "- Total expenses: 70,838.83" in report
    assert "- Net cashflow: 432,975.66" in report
    assert "- Transaction count: 492" in report
    assert "- Income transaction count: 360" in report
    assert "- Expense transaction count: 132" in report
    assert "| severity | check | affected_rows | message |" in report
    assert "| medium | duplicate_transaction_id | 2 | Duplicate transaction IDs may inflate totals or distort transaction counts and may be worth reviewing. |" in report
    assert "| medium | missing_category | 1 | Missing or blank `category` values may affect category breakdowns and large-transaction grouping. |" in report
    assert "| month | income | expenses | net_cashflow | transaction_count |" in report
    assert "| month | income | expenses | net_cashflow | income_change | expenses_change | net_cashflow_change |" in report
    assert "| 2025-07 | 131,645.18 | 20,827.16 | 110,818.02 | 33,512.75 | 3,717.16 | 29,795.59 |" in report
    assert "| seasonal_products | 307,194.49 | 57,330.23 | 249,864.26 | 390 | 60.97% | 80.93% |" in report
    assert "| 2025-07 | seasonal_products | 103,225.18 | 19,145.16 | 84,080.02 | 95 |" in report
    assert "- Seasonal products peak month: 2025-07" in report
    assert "- Seasonal products peak income: 103,225.18" in report
    assert "| 2025-06 | 70,332.43 | 15,435.00 | 54,897.43 | 78 | 58 | 1,540.00 |" in report
    assert "| early_planners | 64,160.10 | 79 | 1,514.00 | 20.89% |" in report
    assert "| Outdoor Bundle | 154,721.05 | 94 | 2,402.00 | 50.37% |" in report
    assert "- Pre peak income: 154,989.19" in report
    assert "- Top pre peak customer segment: early_planners" in report
    assert "- Top pre peak product or service: Outdoor Bundle" in report
    assert "- Best non peak net contribution month: 2025-06" in report
    assert "- Early demand signal: strong" in report
    assert "| Uncategorized | 189.60 | 0.27% | 1 |" in report
    assert "| Stripe | 245,057.86 | 48.64% | 262 |" in report
    assert "| Local Supplier | 35,248.05 | 49.76% | 49 |" in report
    assert "| Office Landlord | rent | operations | 8 | 8 | 1,200.00 | 1,200.00 | 1,200.00 | 0.00 | 2025-01 | 2025-08 |" in report
    assert "| TXN-0327 | 2025-07-13 | inflow | Client F | revenue | advisory | 5,900.00 | 3,985.29 | Amount is high compared with other transactions in the same direction/category group. |" in report
    assert "- Top counterparty `Stripe` represents 48.64% of total income." in report
    assert "- Top vendor `Local Supplier` represents 49.76% of total expenses." in report


def test_save_report_creates_output_directory(tmp_path: Path) -> None:
    output_path = tmp_path / "nested" / "report.md"

    saved_path = save_report("# Sample Report\n", output_path)

    assert saved_path == output_path
    assert output_path.exists()
    assert output_path.read_text(encoding="utf-8") == "# Sample Report\n"
