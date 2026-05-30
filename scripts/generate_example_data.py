from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from transaction_insights.synthetic_data import generate_synthetic_transactions


def main() -> None:
    output_path = ROOT / "examples" / "transactions.csv"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    dataframe = generate_synthetic_transactions()
    dataframe_to_save = dataframe.copy()
    dataframe_to_save["date"] = dataframe_to_save["date"].dt.strftime("%Y-%m-%d")
    dataframe_to_save.to_csv(output_path, index=False)

    print(f"Wrote {len(dataframe_to_save)} rows to {output_path}")


if __name__ == "__main__":
    main()
