# Business Transaction Insights

A small Python CLI project for turning transaction-like CSV data into a compact business insight report.

The project focuses on practical questions a small business might ask about its transactions: cashflow, monthly trends, expense structure, revenue sources, recurring payments, unusual transactions, and basic data quality issues.

This is not banking automation, tax software, or financial advice. It is a portfolio project for business-oriented data analysis with Python.

## Why This Project Exists

Many portfolio analytics projects either stay too abstract or jump too quickly into dashboards. This project is intentionally grounded in a realistic small-business workflow: start with a transaction export, clean it up, and turn it into something a business owner or analyst can review.

The long-term goal is to show how readable Python code can convert transaction-like data into useful operational reporting without pretending to be accounting software.

## Business Questions This Project Will Eventually Answer

- How much cash came in and went out each month?
- Which business lines are growing or showing seasonal patterns?
- Which expense categories are taking the largest share of spend?
- Which clients or channels drive the most revenue?
- Which payments look recurring?
- Which transactions look unusual relative to normal behavior?
- What data quality issues should be reviewed before deeper analysis?

## Phase 3.2 Status

Phase 3.2 adds time-trend, business-line, and early seasonal demand signal analytics:

- a Python CLI loads a synthetic transaction CSV with `pandas`
- a Markdown report includes monthly trend analysis, month-over-month changes, business-line summaries, and simple seasonal pattern highlights
- the report now includes early seasonal demand signals, seasonal customer segment summaries, seasonal product mix, and the best non-peak seasonal contribution month
- reusable analysis functions are available for cashflow, business-line, and time-series reporting
- the example dataset is generated from a deterministic scenario-based synthetic data generator
- focused tests cover CSV loading, analysis outputs, seasonal peaks, and report generation

Recurring payments are not implemented yet. Unusual transaction detection is not implemented yet. Data quality notes are not implemented yet. No formal accounting margin calculation is performed. Net contribution is a simple analytical approximation based on inflows and outflows tagged to each `business_line`. Early seasonal demand uses deterministic signal detection, not statistical significance testing.

## Installation

Create a virtual environment, then install the project dependencies:

```bash
pip install -r requirements.txt
```

For editable local package installs:

```bash
pip install -e .
```

## Regenerating Example Data

The example CSV is produced by a deterministic generator:

```bash
python scripts/generate_example_data.py
```

The generator intentionally creates:

- recurring operational costs
- seasonal product activity from January through August
- early customer segments such as `early_planners`
- peak-season customer segments such as `peak_season_buyers`
- late-season customer segments such as `late_season_buyers`
- one duplicate transaction ID
- one missing category

The generated dataset is large enough to support simple trend and segment analysis scenarios.

## Usage

Run the CLI from the project root:

```bash
python -m transaction_insights \
  --input examples/transactions.csv \
  --output reports/example_report.md
```

The command reads the CSV, computes Phase 3.2 cashflow, business-line, and early seasonal demand summaries, builds a Markdown report, creates the output directory if needed, and writes the file to the path you provide.

## Running Tests

```bash
pytest
```

## Current Limitations

- The report uses simple deterministic summaries rather than deeper statistical interpretation
- The synthetic dataset is intentionally small, simplified, and generated for controlled analysis scenarios
- Early demand signals are deterministic business rules, not statistical significance testing
- Recurring payment detection is not implemented yet
- Unusual transaction detection is not implemented yet
- Data quality notes are not implemented yet
- No formal accounting margin calculation is performed
- Net contribution is only an analytical approximation based on tagged business lines
- No data validation framework exists beyond basic loading and test coverage
- No HTML, JSON, API, database, or dashboard output is included

## Planned Next Phases

Later phases are expected to add:

- recurring payment detection
- unusual transaction detection
- data quality notes
- recommendations
