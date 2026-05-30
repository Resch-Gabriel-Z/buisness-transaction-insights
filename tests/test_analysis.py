import pytest

from transaction_insights.analysis import (
    business_line_summary,
    cashflow_summary,
    expense_breakdown,
    month_over_month_cashflow,
    monthly_cashflow,
    monthly_business_line_cashflow,
    revenue_sources,
    seasonal_pattern_summary,
    vendor_concentration,
)
from transaction_insights.loader import load_transactions


@pytest.fixture
def dataframe():
    return load_transactions("examples/transactions.csv")


def test_cashflow_summary_returns_expected_values(dataframe) -> None:
    summary = cashflow_summary(dataframe)

    assert summary["transaction_count"] == 80
    assert summary["income_transaction_count"] == 29
    assert summary["expense_transaction_count"] == 51
    assert summary["total_income"] == pytest.approx(103241.85)
    assert summary["total_expenses"] == pytest.approx(51598.75)
    assert summary["net_cashflow"] == pytest.approx(51643.10)
    assert summary["average_income_transaction"] == pytest.approx(3560.0637931034485)
    assert summary["average_expense_transaction"] == pytest.approx(1011.7401960784314)


def test_monthly_cashflow_returns_expected_month_rows(dataframe) -> None:
    monthly = monthly_cashflow(dataframe)

    assert monthly["month"].tolist() == [
        "2025-01",
        "2025-02",
        "2025-03",
        "2025-04",
        "2025-05",
        "2025-06",
        "2025-07",
        "2025-08",
    ]
    assert monthly["income"].tolist() == pytest.approx(
        [9130.50, 11890.75, 10335.20, 15085.40, 13100.00, 14700.00, 16200.00, 12800.00]
    )
    assert monthly["expenses"].tolist() == pytest.approx(
        [2913.55, 2593.10, 10272.95, 14586.45, 3243.25, 7340.10, 8116.75, 2532.60]
    )
    assert monthly["net_cashflow"].tolist() == pytest.approx(
        [6216.95, 9297.65, 62.25, 498.95, 9856.75, 7359.90, 8083.25, 10267.40]
    )
    assert monthly["transaction_count"].tolist() == [10, 10, 10, 10, 10, 10, 10, 10]


def test_business_line_summary_returns_expected_contributions(dataframe) -> None:
    summary = business_line_summary(dataframe)

    assert summary["business_line"].tolist() == [
        "advisory",
        "core_services",
        "seasonal_products",
        "operations",
    ]
    assert summary["net_contribution"].tolist() == pytest.approx(
        [29200.00, 25965.50, 14351.20, -17873.60]
    )
    seasonal_products = summary.loc[summary["business_line"] == "seasonal_products"].iloc[0]
    assert seasonal_products["income"] == pytest.approx(45841.85)
    assert seasonal_products["expenses"] == pytest.approx(31490.65)
    assert seasonal_products["share_of_income_percent"] == pytest.approx(44.40239108462314)
    assert seasonal_products["share_of_expenses_percent"] == pytest.approx(61.02986990963929)


def test_monthly_business_line_cashflow_returns_expected_rows(dataframe) -> None:
    monthly = monthly_business_line_cashflow(dataframe)

    assert len(monthly) == 30
    first_row = monthly.iloc[0]
    assert first_row["month"] == "2025-01"
    assert first_row["business_line"] == "advisory"
    assert first_row["income"] == pytest.approx(1850.0)
    assert first_row["expenses"] == pytest.approx(0.0)
    assert first_row["net_contribution"] == pytest.approx(1850.0)
    assert first_row["transaction_count"] == 1
    july_seasonal = monthly.loc[
        (monthly["month"] == "2025-07")
        & (monthly["business_line"] == "seasonal_products")
    ].iloc[0]
    assert july_seasonal["income"] == pytest.approx(13000.0)
    assert july_seasonal["expenses"] == pytest.approx(6620.0)
    assert july_seasonal["net_contribution"] == pytest.approx(6380.0)
    assert july_seasonal["transaction_count"] == 6


def test_month_over_month_cashflow_returns_expected_changes(dataframe) -> None:
    monthly_changes = month_over_month_cashflow(dataframe)

    assert monthly_changes["month"].tolist()[0] == "2025-01"
    assert monthly_changes.iloc[0]["income_change"] == pytest.approx(0.0)
    assert monthly_changes.iloc[0]["expenses_change"] == pytest.approx(0.0)
    assert monthly_changes.iloc[0]["net_cashflow_change"] == pytest.approx(0.0)
    august = monthly_changes.loc[monthly_changes["month"] == "2025-08"].iloc[0]
    assert august["income_change"] == pytest.approx(-3400.0)
    assert august["expenses_change"] == pytest.approx(-5584.15)
    assert august["net_cashflow_change"] == pytest.approx(2184.15)


def test_seasonal_pattern_summary_detects_peak_months(dataframe) -> None:
    summary = seasonal_pattern_summary(dataframe)

    assert summary == {
        "strongest_income_month": "2025-07",
        "weakest_income_month": "2025-01",
        "strongest_net_cashflow_month": "2025-08",
        "weakest_net_cashflow_month": "2025-03",
        "top_business_line_by_income": "seasonal_products",
        "top_business_line_by_net_contribution": "advisory",
        "seasonal_products_peak_month": "2025-07",
        "seasonal_products_peak_income": 13000.0,
    }


def test_expense_breakdown_uses_uncategorized_for_missing_category(dataframe) -> None:
    breakdown = expense_breakdown(dataframe)

    assert breakdown.iloc[0]["category"] == "facilities"
    uncategorized = breakdown.loc[breakdown["category"] == "Uncategorized"].iloc[0]
    assert uncategorized["total_expenses"] == pytest.approx(189.60)
    assert uncategorized["share_of_expenses_percent"] == pytest.approx(0.3674507580120643)
    assert uncategorized["transaction_count"] == 1


def test_revenue_sources_groups_inflows_by_counterparty(dataframe) -> None:
    sources = revenue_sources(dataframe)

    assert sources.iloc[0]["counterparty"] == "Stripe"
    assert sources.iloc[0]["total_income"] == pytest.approx(30541.85)
    assert sources.iloc[0]["share_of_income_percent"] == pytest.approx(29.582819370245687)
    assert sources.iloc[0]["transaction_count"] == 8


def test_vendor_concentration_groups_outflows_by_counterparty(dataframe) -> None:
    vendors = vendor_concentration(dataframe)

    assert vendors.iloc[0]["counterparty"] == "Local Supplier"
    assert vendors.iloc[0]["total_expenses"] == pytest.approx(30645.25)
    assert vendors.iloc[0]["share_of_expenses_percent"] == pytest.approx(59.391458126408104)
    assert vendors.iloc[0]["transaction_count"] == 14
