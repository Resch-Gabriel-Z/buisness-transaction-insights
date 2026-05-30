import pytest

from transaction_insights.analysis import (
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
from transaction_insights.loader import load_transactions
from transaction_insights.transaction_insights import (
    large_transaction_candidates,
    likely_recurring_payments,
    revenue_concentration_notes,
    vendor_concentration_notes,
)


@pytest.fixture
def dataframe():
    return load_transactions("examples/transactions.csv")


def test_cashflow_summary_returns_expected_values(dataframe) -> None:
    summary = cashflow_summary(dataframe)

    assert summary["transaction_count"] == 492
    assert summary["income_transaction_count"] == 360
    assert summary["expense_transaction_count"] == 132
    assert summary["total_income"] == pytest.approx(503814.49)
    assert summary["total_expenses"] == pytest.approx(70838.83)
    assert summary["net_cashflow"] == pytest.approx(432975.66)
    assert summary["average_income_transaction"] == pytest.approx(1399.4846944444444)
    assert summary["average_expense_transaction"] == pytest.approx(536.6578030303031)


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
        [24506.14, 24530.16, 37808.13, 49102.44, 64669.89, 98132.43, 131645.18, 73420.12]
    )
    assert monthly["expenses"].tolist() == pytest.approx(
        [3340.00, 3618.25, 4701.90, 7761.60, 9783.20, 17110.00, 20827.16, 3696.72]
    )
    assert monthly["net_cashflow"].tolist() == pytest.approx(
        [21166.14, 20911.91, 33106.23, 41340.84, 54886.69, 81022.43, 110818.02, 69723.40]
    )
    assert monthly["transaction_count"].tolist() == [29, 31, 42, 54, 68, 91, 108, 69]


def test_business_line_summary_returns_expected_contributions(dataframe) -> None:
    summary = business_line_summary(dataframe)

    assert summary["business_line"].tolist() == [
        "seasonal_products",
        "core_services",
        "advisory",
        "operations",
    ]
    assert summary["net_contribution"].tolist() == pytest.approx(
        [249864.26, 102515.0, 92250.0, -11653.6]
    )
    seasonal_products = summary.loc[summary["business_line"] == "seasonal_products"].iloc[0]
    assert seasonal_products["income"] == pytest.approx(307194.49)
    assert seasonal_products["expenses"] == pytest.approx(57330.23)
    assert seasonal_products["share_of_income_percent"] == pytest.approx(60.97373062850971)
    assert seasonal_products["share_of_expenses_percent"] == pytest.approx(80.93051508614695)


def test_monthly_business_line_cashflow_returns_expected_rows(dataframe) -> None:
    monthly = monthly_business_line_cashflow(dataframe)

    assert len(monthly) == 32
    first_row = monthly.iloc[0]
    assert first_row["month"] == "2025-01"
    assert first_row["business_line"] == "advisory"
    assert first_row["income"] == pytest.approx(6150.0)
    assert first_row["expenses"] == pytest.approx(0.0)
    assert first_row["net_contribution"] == pytest.approx(6150.0)
    assert first_row["transaction_count"] == 3
    july_seasonal = monthly.loc[
        (monthly["month"] == "2025-07")
        & (monthly["business_line"] == "seasonal_products")
    ].iloc[0]
    assert july_seasonal["income"] == pytest.approx(103225.18)
    assert july_seasonal["expenses"] == pytest.approx(19145.16)
    assert july_seasonal["net_contribution"] == pytest.approx(84080.02)
    assert july_seasonal["transaction_count"] == 95


def test_month_over_month_cashflow_returns_expected_changes(dataframe) -> None:
    monthly_changes = month_over_month_cashflow(dataframe)

    assert monthly_changes["month"].tolist()[0] == "2025-01"
    assert monthly_changes.iloc[0]["income_change"] == pytest.approx(0.0)
    assert monthly_changes.iloc[0]["expenses_change"] == pytest.approx(0.0)
    assert monthly_changes.iloc[0]["net_cashflow_change"] == pytest.approx(0.0)
    august = monthly_changes.loc[monthly_changes["month"] == "2025-08"].iloc[0]
    assert august["income_change"] == pytest.approx(-58225.06)
    assert august["expenses_change"] == pytest.approx(-17130.44)
    assert august["net_cashflow_change"] == pytest.approx(-41094.62)


def test_seasonal_pattern_summary_detects_peak_months(dataframe) -> None:
    summary = seasonal_pattern_summary(dataframe)

    assert summary == {
        "strongest_income_month": "2025-07",
        "weakest_income_month": "2025-01",
        "strongest_net_cashflow_month": "2025-07",
        "weakest_net_cashflow_month": "2025-02",
        "top_business_line_by_income": "seasonal_products",
        "top_business_line_by_net_contribution": "seasonal_products",
        "seasonal_products_peak_month": "2025-07",
        "seasonal_products_peak_income": 103225.18,
    }


def test_seasonal_demand_by_month_returns_expected_values(dataframe) -> None:
    seasonal = seasonal_demand_by_month(dataframe)

    assert seasonal["month"].tolist() == [
        "2025-01",
        "2025-02",
        "2025-03",
        "2025-04",
        "2025-05",
        "2025-06",
        "2025-07",
        "2025-08",
    ]
    assert seasonal["income"].tolist() == pytest.approx(
        [5256.14, 7100.16, 12768.13, 22592.44, 36939.89, 70332.43, 103225.18, 48980.12]
    )
    assert seasonal["units_sold"].tolist() == pytest.approx(
        [146.0, 195.0, 334.0, 554.0, 876.0, 1540.0, 2120.0, 1076.0]
    )
    july = seasonal.loc[seasonal["month"] == "2025-07"].iloc[0]
    assert july["income_transaction_count"] == 72
    assert july["net_contribution"] == pytest.approx(84080.02)


def test_seasonal_segment_summary_detects_important_segments(dataframe) -> None:
    segments = seasonal_segment_summary(dataframe)

    assert segments.iloc[0]["customer_segment"] == "peak_season_buyers"
    assert "early_planners" in segments["customer_segment"].tolist()
    early_planners = segments.loc[segments["customer_segment"] == "early_planners"].iloc[0]
    assert early_planners["income"] == pytest.approx(64160.1)
    assert early_planners["transaction_count"] == 79
    assert early_planners["units_sold"] == pytest.approx(1514.0)


def test_seasonal_product_summary_includes_expected_products(dataframe) -> None:
    products = seasonal_product_summary(dataframe)

    assert products["product_or_service"].tolist() == [
        "Outdoor Bundle",
        "Summer Party Kit",
        "Water Balloons",
    ]
    water_balloons = products.loc[products["product_or_service"] == "Water Balloons"].iloc[0]
    assert water_balloons["income"] == pytest.approx(46277.11)
    assert water_balloons["transaction_count"] == 100
    assert water_balloons["units_sold"] == pytest.approx(2151.0)


def test_early_seasonal_demand_summary_returns_signal_metrics(dataframe) -> None:
    summary = early_seasonal_demand_summary(dataframe)

    assert summary["seasonal_peak_month"] == "2025-07"
    assert summary["seasonal_peak_income"] == pytest.approx(103225.18)
    assert summary["pre_peak_income"] == pytest.approx(154989.19)
    assert summary["pre_peak_transaction_count"] == 171
    assert summary["pre_peak_units_sold"] == pytest.approx(3645.0)
    assert summary["pre_peak_income_share_of_total_seasonal_income_percent"] == pytest.approx(
        50.45311522351849
    )
    assert summary["pre_peak_income_share_of_peak_income_percent"] == pytest.approx(
        150.14668901521895
    )
    assert summary["top_pre_peak_customer_segment"] == "early_planners"
    assert summary["top_pre_peak_product_or_service"] == "Outdoor Bundle"
    assert summary["best_non_peak_net_contribution_month"] == "2025-06"
    assert summary["best_non_peak_net_contribution"] == pytest.approx(54897.43)
    assert summary["early_demand_signal"] == "strong"


def test_expense_breakdown_uses_uncategorized_for_missing_category(dataframe) -> None:
    breakdown = expense_breakdown(dataframe)

    assert breakdown.iloc[0]["category"] == "inventory"
    uncategorized = breakdown.loc[breakdown["category"] == "Uncategorized"].iloc[0]
    assert uncategorized["total_expenses"] == pytest.approx(189.60)
    assert uncategorized["share_of_expenses_percent"] == pytest.approx(0.26764966496417824)
    assert uncategorized["transaction_count"] == 1


def test_revenue_sources_groups_inflows_by_counterparty(dataframe) -> None:
    sources = revenue_sources(dataframe)

    assert sources.iloc[0]["counterparty"] == "Stripe"
    assert sources.iloc[0]["total_income"] == pytest.approx(245057.86)
    assert sources.iloc[0]["share_of_income_percent"] == pytest.approx(48.640494639207375)
    assert sources.iloc[0]["transaction_count"] == 262


def test_vendor_concentration_groups_outflows_by_counterparty(dataframe) -> None:
    vendors = vendor_concentration(dataframe)

    assert vendors.iloc[0]["counterparty"] == "Local Supplier"
    assert vendors.iloc[0]["total_expenses"] == pytest.approx(35248.05)
    assert vendors.iloc[0]["share_of_expenses_percent"] == pytest.approx(49.758091713259525)
    assert vendors.iloc[0]["transaction_count"] == 49


def test_likely_recurring_payments_detects_known_recurring_vendors(dataframe) -> None:
    recurring = likely_recurring_payments(dataframe)

    assert "Office Landlord" in recurring["counterparty"].tolist()
    assert "Google Workspace" in recurring["counterparty"].tolist()
    office_landlord = recurring.loc[recurring["counterparty"] == "Office Landlord"].iloc[0]
    assert office_landlord["month_count"] == 8
    assert office_landlord["average_amount"] == pytest.approx(1200.0)
    assert office_landlord["first_month"] == "2025-01"
    assert office_landlord["last_month"] == "2025-08"


def test_large_transaction_candidates_returns_deterministic_review_rows(dataframe) -> None:
    candidates = large_transaction_candidates(dataframe)

    expected_columns = {
        "transaction_id",
        "date",
        "direction",
        "counterparty",
        "category",
        "business_line",
        "amount",
        "group_threshold",
        "reason",
    }
    assert expected_columns.issubset(set(candidates.columns))
    assert len(candidates) == 7
    assert candidates.iloc[0]["counterparty"] == "Client F"
    assert candidates.iloc[0]["amount"] == pytest.approx(5900.0)
    assert "fraud" not in " ".join(candidates["reason"].str.lower().tolist())
    assert "suspicious" not in " ".join(candidates["reason"].str.lower().tolist())


def test_revenue_concentration_notes_return_descriptive_output(dataframe) -> None:
    notes = revenue_concentration_notes(dataframe)

    assert notes
    assert "48.64%" in notes[0]
    assert any("may be worth reviewing" in note.lower() for note in notes)


def test_vendor_concentration_notes_return_descriptive_output(dataframe) -> None:
    notes = vendor_concentration_notes(dataframe)

    assert notes
    assert "49.76%" in notes[0]
    assert any("dependency worth reviewing" in note.lower() for note in notes)
