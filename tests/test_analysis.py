import pytest

from transaction_insights.analysis import (
    cashflow_summary,
    expense_breakdown,
    monthly_cashflow,
    revenue_sources,
    vendor_concentration,
)
from transaction_insights.loader import load_transactions


@pytest.fixture
def dataframe():
    return load_transactions("examples/transactions.csv")


def test_cashflow_summary_returns_expected_values(dataframe) -> None:
    summary = cashflow_summary(dataframe)

    assert summary["transaction_count"] == 40
    assert summary["income_transaction_count"] == 15
    assert summary["expense_transaction_count"] == 25
    assert summary["total_income"] == pytest.approx(46441.85)
    assert summary["total_expenses"] == pytest.approx(30366.05)
    assert summary["net_cashflow"] == pytest.approx(16075.80)
    assert summary["average_income_transaction"] == pytest.approx(3096.1233333333334)
    assert summary["average_expense_transaction"] == pytest.approx(1214.642)


def test_monthly_cashflow_returns_expected_month_rows(dataframe) -> None:
    monthly = monthly_cashflow(dataframe)

    assert monthly["month"].tolist() == ["2025-01", "2025-02", "2025-03", "2025-04"]
    assert monthly["income"].tolist() == pytest.approx([9130.50, 11890.75, 10335.20, 15085.40])
    assert monthly["expenses"].tolist() == pytest.approx([2913.55, 2593.10, 10272.95, 14586.45])
    assert monthly["net_cashflow"].tolist() == pytest.approx([6216.95, 9297.65, 62.25, 498.95])
    assert monthly["transaction_count"].tolist() == [10, 10, 10, 10]


def test_expense_breakdown_uses_uncategorized_for_missing_category(dataframe) -> None:
    breakdown = expense_breakdown(dataframe)

    assert breakdown.iloc[0]["category"] == "facilities"
    uncategorized = breakdown.loc[breakdown["category"] == "Uncategorized"].iloc[0]
    assert uncategorized["total_expenses"] == pytest.approx(189.60)
    assert uncategorized["share_of_expenses_percent"] == pytest.approx(0.6243815050031202)
    assert uncategorized["transaction_count"] == 1


def test_revenue_sources_groups_inflows_by_counterparty(dataframe) -> None:
    sources = revenue_sources(dataframe)

    assert sources.iloc[0]["counterparty"] == "Client A"
    assert sources.iloc[0]["total_income"] == pytest.approx(12800.00)
    assert sources.iloc[0]["share_of_income_percent"] == pytest.approx(27.56134822363881)
    assert sources.iloc[0]["transaction_count"] == 4


def test_vendor_concentration_groups_outflows_by_counterparty(dataframe) -> None:
    vendors = vendor_concentration(dataframe)

    assert vendors.iloc[0]["counterparty"] == "Local Supplier"
    assert vendors.iloc[0]["total_expenses"] == pytest.approx(21095.25)
    assert vendors.iloc[0]["share_of_expenses_percent"] == pytest.approx(69.46985202224194)
    assert vendors.iloc[0]["transaction_count"] == 7
