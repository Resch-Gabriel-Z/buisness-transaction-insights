# Input Assumptions

This project expects transaction-like CSV data that is reasonably clean and consistently tagged.

## Core Columns

Required or strongly expected:

```text
transaction_id
date
counterparty
amount
direction
category
business_line
```

Useful for seasonal and product analysis:

```text
customer_segment
product_or_service
units
```

## Core Assumptions

- `date` is parseable as a transaction date.
- `amount` is a positive transaction magnitude.
- `direction` determines whether a row is income or expense.
- `direction` should normally be `inflow` or `outflow`.
- `business_line` values are applied consistently.
- `product_or_service` is used consistently when product mix matters.
- `customer_segment` is used consistently when segment analysis matters.
- `units` is populated for product-like inflow rows when unit analysis matters.

## Good Convention

```text
amount=3200.00, direction=inflow
amount=1200.00, direction=outflow
business_line=seasonal_products
product_or_service=Summer Party Kit
customer_segment=early_planners
units=24
```

## Risky Or Misleading Convention

```text
amount=-1200.00, direction=outflow
amount=3200.00, direction=credit
business_line=Seasonal Products
business_line=seasonal_products
product_or_service=summer party kit
product_or_service=Summer Party Kit
```

These patterns can distort summaries because the current project does not normalize every possible real-world convention.

## Interpretation Boundaries

- Net contribution is not formal accounting margin.
- Early seasonal demand signals are deterministic rules, not statistical significance testing.
- Likely recurring payment detection works best when `counterparty`, `category`, and `business_line` are applied consistently.
- Large transaction candidate detection works best when categories are meaningful and not too sparse.
- Concentration notes depend on counterparties being identified consistently.
- Aggregate payout rows may hide mixed products or segments.
- Aggregate payout rows such as Stripe may represent many underlying customers and can make concentration notes less precise.
- Mixed currencies are not converted.
- Missing or inconsistent `units` weaken product-level interpretation.
- Missing or inconsistent `customer_segment` values weaken segment-level interpretation.
- Expenses tagged to the wrong `business_line` can distort contribution summaries.
- Duplicate transactions can inflate totals.
- Refunds and chargebacks are not modeled separately unless the input explicitly represents them in a consistent way.

## Data Quality Notes

The tool includes data quality notes that warn about issues that may affect interpretation.

- It does not repair data.
- It does not replace data contracts, accounting validation, or domain review.
- It does not certify that a dataset is correct.
- The user remains responsible for confirming business meaning and correctness.

## Practical Guidance

Use this tool when you want a business-oriented descriptive summary from reasonably tidy transaction-like data. Be cautious when using it on raw exports with inconsistent naming, signed amount conventions, mixed currencies, or weak product and segment tagging.
