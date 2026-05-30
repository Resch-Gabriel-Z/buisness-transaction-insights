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

## Phase 1 Status

Phase 1 is the minimal working version:

- a Python CLI loads a synthetic transaction CSV with `pandas`
- a Markdown report is generated with basic dataset and cashflow summary information
- focused tests cover CSV loading and report output

This phase does not yet include advanced analytics, visualizations, recommendations, or anomaly logic.

## Installation

Create a virtual environment, then install the project dependencies:

```bash
pip install -r requirements.txt
```

For editable local package installs:

```bash
pip install -e .
```

## Usage

Run the CLI from the project root:

```bash
python -m transaction_insights \
  --input examples/transactions.csv \
  --output reports/example_report.md
```

The command reads the CSV, builds a simple Markdown report, creates the output directory if needed, and writes the file to the path you provide.

## Running Tests

```bash
pytest
```

## Current Limitations

- Phase 1 only reports basic metadata and total inflow/outflow values
- The synthetic dataset is intentionally small and simplified
- No monthly rollups, category summaries, or trend analysis are included yet
- No data validation framework exists beyond basic loading and test coverage
- No HTML, JSON, API, database, or dashboard output is included

## Planned Next Phases

Later phases are expected to add:

- monthly cashflow analytics
- trend and seasonal pattern analysis
- expense breakdown
- revenue source analysis
- recurring payment detection
- unusual transaction detection
- data quality notes
- recommendations
