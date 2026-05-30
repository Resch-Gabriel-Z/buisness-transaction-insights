from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_transactions(csv_path: str | Path) -> pd.DataFrame:
    """Load transaction data from CSV and parse the date column when present."""
    path = Path(csv_path)
    dataframe = pd.read_csv(path)

    if "date" in dataframe.columns:
        dataframe["date"] = pd.to_datetime(dataframe["date"])

    return dataframe
