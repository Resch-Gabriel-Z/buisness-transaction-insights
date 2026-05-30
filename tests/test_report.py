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
    assert "## Basic Totals" in report


def test_generate_basic_report_includes_row_count_and_totals() -> None:
    dataframe = load_transactions("examples/transactions.csv")

    report = generate_basic_report(dataframe, "examples/transactions.csv")

    assert "- Number of rows: 40" in report
    assert "- Total income: 46,441.85" in report
    assert "- Total expenses: 30,366.05" in report
    assert "- Net cashflow: 16,075.80" in report


def test_save_report_creates_output_directory(tmp_path: Path) -> None:
    output_path = tmp_path / "nested" / "report.md"

    saved_path = save_report("# Sample Report\n", output_path)

    assert saved_path == output_path
    assert output_path.exists()
    assert output_path.read_text(encoding="utf-8") == "# Sample Report\n"
