from pathlib import Path

import pandas as pd

from transaction_insights.loader import load_transactions


def test_load_transactions_reads_csv() -> None:
    dataframe = load_transactions("examples/transactions.csv")

    assert not dataframe.empty
    assert len(dataframe) >= 30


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
    }

    assert expected_columns.issubset(set(dataframe.columns))
