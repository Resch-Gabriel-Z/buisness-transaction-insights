import pandas as pd

from transaction_insights.synthetic_data import generate_synthetic_transactions


def test_generate_synthetic_transactions_returns_non_empty_dataframe() -> None:
    dataframe = generate_synthetic_transactions()

    assert not dataframe.empty
    assert len(dataframe) >= 400


def test_generate_synthetic_transactions_includes_required_columns() -> None:
    dataframe = generate_synthetic_transactions()

    expected_columns = {
        "transaction_id",
        "date",
        "account",
        "description",
        "counterparty",
        "amount",
        "currency",
        "direction",
        "category",
        "payment_method",
        "business_line",
        "customer_segment",
        "product_or_service",
        "units",
    }

    assert expected_columns.issubset(set(dataframe.columns))


def test_generate_synthetic_transactions_is_deterministic() -> None:
    left = generate_synthetic_transactions()
    right = generate_synthetic_transactions()

    pd.testing.assert_frame_equal(left, right)


def test_seasonal_products_peak_income_occurs_in_july() -> None:
    dataframe = generate_synthetic_transactions()
    directions = dataframe["direction"].str.lower()

    seasonal = dataframe.loc[
        directions.eq("inflow") & dataframe["business_line"].eq("seasonal_products")
    ].copy()
    seasonal["month"] = seasonal["date"].dt.strftime("%Y-%m")

    monthly_income = seasonal.groupby("month", as_index=False).agg(amount=("amount", "sum"))
    peak_row = monthly_income.sort_values(["amount", "month"], ascending=[False, True]).iloc[0]

    assert peak_row["month"] == "2025-07"


def test_early_planners_appear_before_july() -> None:
    dataframe = generate_synthetic_transactions()

    early_planners = dataframe.loc[dataframe["customer_segment"] == "early_planners"]

    assert not early_planners.empty
    assert early_planners["date"].dt.strftime("%Y-%m").max() < "2025-07"


def test_peak_season_buyers_appear_in_june_and_july() -> None:
    dataframe = generate_synthetic_transactions()

    peak_buyers = dataframe.loc[dataframe["customer_segment"] == "peak_season_buyers"]

    assert not peak_buyers.empty
    assert sorted(peak_buyers["date"].dt.strftime("%Y-%m").unique().tolist()) == [
        "2025-06",
        "2025-07",
    ]


def test_late_season_buyers_appear_in_august() -> None:
    dataframe = generate_synthetic_transactions()

    late_buyers = dataframe.loc[dataframe["customer_segment"] == "late_season_buyers"]

    assert not late_buyers.empty
    assert sorted(late_buyers["date"].dt.strftime("%Y-%m").unique().tolist()) == ["2025-08"]


def test_duplicate_transaction_id_exists() -> None:
    dataframe = generate_synthetic_transactions()

    assert dataframe["transaction_id"].duplicated().any()


def test_missing_category_exists() -> None:
    dataframe = generate_synthetic_transactions()

    category = dataframe["category"].fillna("").astype(str).str.strip()
    assert category.eq("").any()
