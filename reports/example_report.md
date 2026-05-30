# Business Transaction Insight Report

## Overview
- Dataset filename: `transactions.csv`
- Number of rows: 40
- Number of columns: 11

## Columns
- Column names: transaction_id, date, account, description, counterparty, amount, currency, direction, category, payment_method, business_line

## Date Range
- Earliest date: 2025-01-03
- Latest date: 2025-04-29

## Cashflow Summary
- Total income: 46,441.85
- Total expenses: 30,366.05
- Net cashflow: 16,075.80
- Transaction count: 40
- Income transaction count: 15
- Expense transaction count: 25
- Average income transaction: 3,096.12
- Average expense transaction: 1,214.64

## Monthly Cashflow
| month | income | expenses | net_cashflow | transaction_count |
| --- | --- | --- | --- | --- |
| 2025-01 | 9,130.50 | 2,913.55 | 6,216.95 | 10 |
| 2025-02 | 11,890.75 | 2,593.10 | 9,297.65 | 10 |
| 2025-03 | 10,335.20 | 10,272.95 | 62.25 | 10 |
| 2025-04 | 15,085.40 | 14,586.45 | 498.95 | 10 |

## Expense Breakdown
| category | total_expenses | share_of_expenses_percent | transaction_count |
| --- | --- | --- | --- |
| facilities | 12,000.00 | 39.52% | 1 |
| equipment | 7,700.00 | 25.36% | 2 |
| rent | 4,800.00 | 15.81% | 4 |
| marketing | 1,995.00 | 6.57% | 4 |
| contractors | 1,400.00 | 4.61% | 2 |
| inventory | 1,205.65 | 3.97% | 3 |
| cloud_infrastructure | 883.80 | 2.91% | 4 |
| software | 192.00 | 0.63% | 4 |
| Uncategorized | 189.60 | 0.62% | 1 |

## Revenue Sources
| counterparty | total_income | share_of_income_percent | transaction_count |
| --- | --- | --- | --- |
| Client A | 12,800.00 | 27.56% | 4 |
| Stripe | 8,841.85 | 19.04% | 4 |
| Client F | 6,800.00 | 14.64% | 1 |
| Client E | 5,400.00 | 11.63% | 1 |
| Client B | 4,550.00 | 9.80% | 2 |
| Client D | 4,100.00 | 8.83% | 1 |
| Client C | 3,950.00 | 8.51% | 2 |

## Vendor Concentration
| counterparty | total_expenses | share_of_expenses_percent | transaction_count |
| --- | --- | --- | --- |
| Local Supplier | 21,095.25 | 69.47% | 7 |
| Office Landlord | 4,800.00 | 15.81% | 4 |
| Meta Ads | 1,995.00 | 6.57% | 4 |
| Freelance Designer | 1,400.00 | 4.61% | 2 |
| AWS | 883.80 | 2.91% | 4 |
| Google Workspace | 192.00 | 0.63% | 4 |
