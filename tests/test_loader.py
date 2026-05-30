from pathlib import Path

import pandas as pd

from transaction_insights.loader import load_transactions


def test_load_transactions_reads_csv() -> None:
    dataframe = load_transactions("examples/transactions.csv")

    assert not dataframe.empty
    assert len(dataframe) >= 400


def test_load_transactions_parses_date_column() -> None:
    dataframe = load_transactions("examples/transactions.csv")

    assert pd.api.types.is_datetime64_any_dtype(dataframe["date"])


def test_load_transactions_includes_expected_columns() -> None:
    dataframe = load_transactions(Path("examples/transactions.csv"))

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


def test_load_transactions_covers_january_through_august_2025() -> None:
    dataframe = load_transactions("examples/transactions.csv")

    months = dataframe["date"].dt.strftime("%Y-%m")

    assert months.min() == "2025-01"
    assert months.max() == "2025-08"
    assert months.nunique() == 8
