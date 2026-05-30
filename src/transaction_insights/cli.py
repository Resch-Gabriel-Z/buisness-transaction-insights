from __future__ import annotations

import argparse

from .loader import load_transactions
from .report import generate_basic_report, save_report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate a basic Markdown report from a transaction CSV file."
    )
    parser.add_argument("--input", required=True, help="Path to the input transaction CSV.")
    parser.add_argument("--output", required=True, help="Path to write the Markdown report.")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    dataframe = load_transactions(args.input)
    report = generate_basic_report(dataframe, args.input)
    output_path = save_report(report, args.output)
    print(f"Report written to {output_path}")
