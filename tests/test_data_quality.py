import pandas as pd

from transaction_insights.data_quality import data_quality_notes
from transaction_insights.loader import load_transactions


def test_data_quality_notes_detect_duplicate_transaction_ids() -> None:
    dataframe = load_transactions("examples/transactions.csv")

    notes = data_quality_notes(dataframe)

    duplicate_note = next(note for note in notes if note["check"] == "duplicate_transaction_id")
    assert duplicate_note["severity"] == "medium"
    assert duplicate_note["affected_rows"] == 2


def test_data_quality_notes_detect_missing_category() -> None:
    dataframe = load_transactions("examples/transactions.csv")

    notes = data_quality_notes(dataframe)

    category_note = next(note for note in notes if note["check"] == "missing_category")
    assert category_note["severity"] == "medium"
    assert category_note["affected_rows"] == 1


def test_data_quality_notes_detect_invalid_direction_values() -> None:
    dataframe = pd.DataFrame(
        {
            "transaction_id": ["T1"],
            "date": [pd.Timestamp("2025-01-01")],
            "counterparty": ["Vendor A"],
            "amount": [100.0],
            "direction": ["credit"],
            "category": ["software"],
            "business_line": ["operations"],
            "currency": ["USD"],
        }
    )

    notes = data_quality_notes(dataframe)

    direction_note = next(note for note in notes if note["check"] == "invalid_direction_value")
    assert direction_note["severity"] == "high"
    assert direction_note["affected_rows"] == 1


def test_data_quality_notes_detect_negative_amount_values() -> None:
    dataframe = pd.DataFrame(
        {
            "transaction_id": ["T1"],
            "date": [pd.Timestamp("2025-01-01")],
            "counterparty": ["Vendor A"],
            "amount": [-100.0],
            "direction": ["outflow"],
            "category": ["software"],
            "business_line": ["operations"],
            "currency": ["USD"],
        }
    )

    notes = data_quality_notes(dataframe)

    amount_note = next(note for note in notes if note["check"] == "negative_amount")
    assert amount_note["severity"] == "high"
    assert amount_note["affected_rows"] == 1


def test_data_quality_notes_detect_mixed_currencies() -> None:
    dataframe = pd.DataFrame(
        {
            "transaction_id": ["T1", "T2"],
            "date": [pd.Timestamp("2025-01-01"), pd.Timestamp("2025-01-02")],
            "counterparty": ["Vendor A", "Vendor B"],
            "amount": [100.0, 200.0],
            "direction": ["outflow", "outflow"],
            "category": ["software", "software"],
            "business_line": ["operations", "operations"],
            "currency": ["USD", "EUR"],
        }
    )

    notes = data_quality_notes(dataframe)

    currency_note = next(note for note in notes if note["check"] == "mixed_currency")
    assert currency_note["severity"] == "high"
    assert currency_note["affected_rows"] == 2


def test_data_quality_notes_detect_missing_seasonal_fields() -> None:
    dataframe = pd.DataFrame(
        {
            "transaction_id": ["T1"],
            "date": [pd.Timestamp("2025-01-01")],
            "counterparty": ["Stripe"],
            "amount": [100.0],
            "direction": ["inflow"],
            "category": ["revenue"],
            "business_line": ["seasonal_products"],
            "currency": ["USD"],
            "customer_segment": [""],
            "product_or_service": [""],
            "units": [0],
        }
    )

    notes = data_quality_notes(dataframe)
    checks = {note["check"] for note in notes}

    assert "missing_seasonal_product_or_service" in checks
    assert "missing_seasonal_customer_segment" in checks
    assert "zero_seasonal_units" in checks
