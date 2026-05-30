# Business Transaction Insight Report

## Overview
- Dataset filename: `transactions.csv`
- Number of rows: 80
- Number of columns: 11

## Columns
- Column names: transaction_id, date, account, description, counterparty, amount, currency, direction, category, payment_method, business_line

## Date Range
- Earliest date: 2025-01-03
- Latest date: 2025-08-27

## Cashflow Summary
- Total income: 103,241.85
- Total expenses: 51,598.75
- Net cashflow: 51,643.10
- Transaction count: 80
- Income transaction count: 29
- Expense transaction count: 51
- Average income transaction: 3,560.06
- Average expense transaction: 1,011.74

## Monthly Cashflow
| month | income | expenses | net_cashflow | transaction_count |
| --- | --- | --- | --- | --- |
| 2025-01 | 9,130.50 | 2,913.55 | 6,216.95 | 10 |
| 2025-02 | 11,890.75 | 2,593.10 | 9,297.65 | 10 |
| 2025-03 | 10,335.20 | 10,272.95 | 62.25 | 10 |
| 2025-04 | 15,085.40 | 14,586.45 | 498.95 | 10 |
| 2025-05 | 13,100.00 | 3,243.25 | 9,856.75 | 10 |
| 2025-06 | 14,700.00 | 7,340.10 | 7,359.90 | 10 |
| 2025-07 | 16,200.00 | 8,116.75 | 8,083.25 | 10 |
| 2025-08 | 12,800.00 | 2,532.60 | 10,267.40 | 10 |

## Month-over-Month Changes
| month | income | expenses | net_cashflow | income_change | expenses_change | net_cashflow_change |
| --- | --- | --- | --- | --- | --- | --- |
| 2025-01 | 9,130.50 | 2,913.55 | 6,216.95 | 0.00 | 0.00 | 0.00 |
| 2025-02 | 11,890.75 | 2,593.10 | 9,297.65 | 2,760.25 | -320.45 | 3,080.70 |
| 2025-03 | 10,335.20 | 10,272.95 | 62.25 | -1,555.55 | 7,679.85 | -9,235.40 |
| 2025-04 | 15,085.40 | 14,586.45 | 498.95 | 4,750.20 | 4,313.50 | 436.70 |
| 2025-05 | 13,100.00 | 3,243.25 | 9,856.75 | -1,985.40 | -11,343.20 | 9,357.80 |
| 2025-06 | 14,700.00 | 7,340.10 | 7,359.90 | 1,600.00 | 4,096.85 | -2,496.85 |
| 2025-07 | 16,200.00 | 8,116.75 | 8,083.25 | 1,500.00 | 776.65 | 723.35 |
| 2025-08 | 12,800.00 | 2,532.60 | 10,267.40 | -3,400.00 | -5,584.15 | 2,184.15 |

## Business Line Summary
| business_line | income | expenses | net_contribution | transaction_count | share_of_income_percent | share_of_expenses_percent |
| --- | --- | --- | --- | --- | --- | --- |
| advisory | 29,200.00 | 0.00 | 29,200.00 | 9 | 28.28% | 0.00% |
| core_services | 28,200.00 | 2,234.50 | 25,965.50 | 18 | 27.31% | 4.33% |
| seasonal_products | 45,841.85 | 31,490.65 | 14,351.20 | 34 | 44.40% | 61.03% |
| operations | 0.00 | 17,873.60 | -17,873.60 | 19 | 0.00% | 34.64% |

## Monthly Business Line Cashflow
| month | business_line | income | expenses | net_contribution | transaction_count |
| --- | --- | --- | --- | --- | --- |
| 2025-01 | advisory | 1,850.00 | 0.00 | 1,850.00 | 1 |
| 2025-01 | core_services | 5,800.00 | 210.35 | 5,589.65 | 3 |
| 2025-01 | operations | 0.00 | 1,248.00 | -1,248.00 | 2 |
| 2025-01 | seasonal_products | 1,480.50 | 1,455.20 | 25.30 | 4 |
| 2025-02 | advisory | 1,950.00 | 0.00 | 1,950.00 | 1 |
| 2025-02 | core_services | 3,200.00 | 218.40 | 2,981.60 | 2 |
| 2025-02 | operations | 0.00 | 1,437.60 | -1,437.60 | 3 |
| 2025-02 | seasonal_products | 6,740.75 | 937.10 | 5,803.65 | 4 |
| 2025-03 | advisory | 5,400.00 | 0.00 | 5,400.00 | 1 |
| 2025-03 | core_services | 3,200.00 | 604.95 | 2,595.05 | 3 |
| 2025-03 | operations | 0.00 | 8,948.00 | -8,948.00 | 4 |
| 2025-03 | seasonal_products | 1,735.20 | 720.00 | 1,015.20 | 2 |
| 2025-04 | advisory | 8,900.00 | 0.00 | 8,900.00 | 2 |
| 2025-04 | core_services | 3,200.00 | 230.10 | 2,969.90 | 2 |
| 2025-04 | operations | 0.00 | 1,248.00 | -1,248.00 | 2 |
| 2025-04 | seasonal_products | 2,985.40 | 13,108.35 | -10,122.95 | 4 |
| 2025-05 | advisory | 6,300.00 | 0.00 | 6,300.00 | 2 |
| 2025-05 | core_services | 3,200.00 | 235.25 | 2,964.75 | 2 |
| 2025-05 | operations | 0.00 | 1,248.00 | -1,248.00 | 2 |
| 2025-05 | seasonal_products | 3,600.00 | 1,760.00 | 1,840.00 | 4 |
| 2025-06 | core_services | 3,200.00 | 242.10 | 2,957.90 | 2 |
| 2025-06 | operations | 0.00 | 1,248.00 | -1,248.00 | 2 |
| 2025-06 | seasonal_products | 11,500.00 | 5,850.00 | 5,650.00 | 6 |
| 2025-07 | core_services | 3,200.00 | 248.75 | 2,951.25 | 2 |
| 2025-07 | operations | 0.00 | 1,248.00 | -1,248.00 | 2 |
| 2025-07 | seasonal_products | 13,000.00 | 6,620.00 | 6,380.00 | 6 |
| 2025-08 | advisory | 4,800.00 | 0.00 | 4,800.00 | 2 |
| 2025-08 | core_services | 3,200.00 | 244.60 | 2,955.40 | 2 |
| 2025-08 | operations | 0.00 | 1,248.00 | -1,248.00 | 2 |
| 2025-08 | seasonal_products | 4,800.00 | 1,040.00 | 3,760.00 | 4 |

## Seasonal Pattern Summary
- Strongest income month: 2025-07
- Weakest income month: 2025-01
- Strongest net cashflow month: 2025-08
- Weakest net cashflow month: 2025-03
- Top business line by income: seasonal_products
- Top business line by net contribution: advisory
- Seasonal products peak month: 2025-07
- Seasonal products peak income: 13,000.00

## Expense Breakdown
| category | total_expenses | share_of_expenses_percent | transaction_count |
| --- | --- | --- | --- |
| facilities | 17,900.00 | 34.69% | 3 |
| rent | 9,600.00 | 18.61% | 8 |
| equipment | 7,700.00 | 14.92% | 2 |
| marketing | 5,185.00 | 10.05% | 8 |
| inventory | 4,855.65 | 9.41% | 8 |
| contractors | 3,930.00 | 7.62% | 5 |
| cloud_infrastructure | 1,854.50 | 3.59% | 8 |
| software | 384.00 | 0.74% | 8 |
| Uncategorized | 189.60 | 0.37% | 1 |

## Revenue Sources
| counterparty | total_income | share_of_income_percent | transaction_count |
| --- | --- | --- | --- |
| Stripe | 30,541.85 | 29.58% | 8 |
| Client A | 25,600.00 | 24.80% | 8 |
| Client D | 15,300.00 | 14.82% | 3 |
| Client B | 8,850.00 | 8.57% | 4 |
| Client F | 6,800.00 | 6.59% | 1 |
| Client C | 6,550.00 | 6.34% | 3 |
| Client E | 5,400.00 | 5.23% | 1 |
| Client G | 4,200.00 | 4.07% | 1 |

## Vendor Concentration
| counterparty | total_expenses | share_of_expenses_percent | transaction_count |
| --- | --- | --- | --- |
| Local Supplier | 30,645.25 | 59.39% | 14 |
| Office Landlord | 9,600.00 | 18.61% | 8 |
| Meta Ads | 5,185.00 | 10.05% | 8 |
| Freelance Designer | 3,930.00 | 7.62% | 5 |
| AWS | 1,854.50 | 3.59% | 8 |
| Google Workspace | 384.00 | 0.74% | 8 |
