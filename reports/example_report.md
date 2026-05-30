# Business Transaction Insight Report

## Overview
- Dataset filename: `transactions.csv`
- Number of rows: 492
- Number of columns: 14

## Columns
- Column names: transaction_id, date, account, description, counterparty, amount, currency, direction, category, payment_method, business_line, customer_segment, product_or_service, units

## Date Range
- Earliest date: 2025-01-01
- Latest date: 2025-08-27

## Data Quality Notes
| severity | check | affected_rows | message |
| --- | --- | --- | --- |
| medium | duplicate_transaction_id | 2 | Duplicate transaction IDs may inflate totals or distort transaction counts and may be worth reviewing. |
| medium | missing_category | 1 | Missing or blank `category` values may affect category breakdowns and large-transaction grouping. |

## Cashflow Summary
- Total income: 503,814.49
- Total expenses: 70,838.83
- Net cashflow: 432,975.66
- Transaction count: 492
- Income transaction count: 360
- Expense transaction count: 132
- Average income transaction: 1,399.48
- Average expense transaction: 536.66

## Monthly Cashflow
| month | income | expenses | net_cashflow | transaction_count |
| --- | --- | --- | --- | --- |
| 2025-01 | 24,506.14 | 3,340.00 | 21,166.14 | 29 |
| 2025-02 | 24,530.16 | 3,618.25 | 20,911.91 | 31 |
| 2025-03 | 37,808.13 | 4,701.90 | 33,106.23 | 42 |
| 2025-04 | 49,102.44 | 7,761.60 | 41,340.84 | 54 |
| 2025-05 | 64,669.89 | 9,783.20 | 54,886.69 | 68 |
| 2025-06 | 98,132.43 | 17,110.00 | 81,022.43 | 91 |
| 2025-07 | 131,645.18 | 20,827.16 | 110,818.02 | 108 |
| 2025-08 | 73,420.12 | 3,696.72 | 69,723.40 | 69 |

## Month-over-Month Changes
| month | income | expenses | net_cashflow | income_change | expenses_change | net_cashflow_change |
| --- | --- | --- | --- | --- | --- | --- |
| 2025-01 | 24,506.14 | 3,340.00 | 21,166.14 | 0.00 | 0.00 | 0.00 |
| 2025-02 | 24,530.16 | 3,618.25 | 20,911.91 | 24.02 | 278.25 | -254.23 |
| 2025-03 | 37,808.13 | 4,701.90 | 33,106.23 | 13,277.97 | 1,083.65 | 12,194.32 |
| 2025-04 | 49,102.44 | 7,761.60 | 41,340.84 | 11,294.31 | 3,059.70 | 8,234.61 |
| 2025-05 | 64,669.89 | 9,783.20 | 54,886.69 | 15,567.45 | 2,021.60 | 13,545.85 |
| 2025-06 | 98,132.43 | 17,110.00 | 81,022.43 | 33,462.54 | 7,326.80 | 26,135.74 |
| 2025-07 | 131,645.18 | 20,827.16 | 110,818.02 | 33,512.75 | 3,717.16 | 29,795.59 |
| 2025-08 | 73,420.12 | 3,696.72 | 69,723.40 | -58,225.06 | -17,130.44 | -41,094.62 |

## Business Line Summary
| business_line | income | expenses | net_contribution | transaction_count | share_of_income_percent | share_of_expenses_percent |
| --- | --- | --- | --- | --- | --- | --- |
| seasonal_products | 307,194.49 | 57,330.23 | 249,864.26 | 390 | 60.97% | 80.93% |
| core_services | 104,370.00 | 1,855.00 | 102,515.00 | 47 | 20.72% | 2.62% |
| advisory | 92,250.00 | 0.00 | 92,250.00 | 30 | 18.31% | 0.00% |
| operations | 0.00 | 11,653.60 | -11,653.60 | 25 | 0.00% | 16.45% |

## Monthly Business Line Cashflow
| month | business_line | income | expenses | net_contribution | transaction_count |
| --- | --- | --- | --- | --- | --- |
| 2025-01 | advisory | 6,150.00 | 0.00 | 6,150.00 | 3 |
| 2025-01 | core_services | 13,100.00 | 214.00 | 12,886.00 | 6 |
| 2025-01 | operations | 0.00 | 1,433.00 | -1,433.00 | 3 |
| 2025-01 | seasonal_products | 5,256.14 | 1,693.00 | 3,563.14 | 17 |
| 2025-02 | advisory | 6,650.00 | 0.00 | 6,650.00 | 3 |
| 2025-02 | core_services | 10,780.00 | 218.00 | 10,562.00 | 5 |
| 2025-02 | operations | 0.00 | 1,622.60 | -1,622.60 | 4 |
| 2025-02 | seasonal_products | 7,100.16 | 1,777.65 | 5,322.51 | 19 |
| 2025-03 | advisory | 11,800.00 | 0.00 | 11,800.00 | 4 |
| 2025-03 | core_services | 13,240.00 | 223.00 | 13,017.00 | 6 |
| 2025-03 | operations | 0.00 | 1,433.00 | -1,433.00 | 3 |
| 2025-03 | seasonal_products | 12,768.13 | 3,045.90 | 9,722.23 | 29 |
| 2025-04 | advisory | 13,200.00 | 0.00 | 13,200.00 | 4 |
| 2025-04 | core_services | 13,310.00 | 229.00 | 13,081.00 | 6 |
| 2025-04 | operations | 0.00 | 1,433.00 | -1,433.00 | 3 |
| 2025-04 | seasonal_products | 22,592.44 | 6,099.60 | 16,492.84 | 41 |
| 2025-05 | advisory | 14,350.00 | 0.00 | 14,350.00 | 4 |
| 2025-05 | core_services | 13,380.00 | 235.00 | 13,145.00 | 6 |
| 2025-05 | operations | 0.00 | 1,433.00 | -1,433.00 | 3 |
| 2025-05 | seasonal_products | 36,939.89 | 8,115.20 | 28,824.69 | 55 |
| 2025-06 | advisory | 14,350.00 | 0.00 | 14,350.00 | 4 |
| 2025-06 | core_services | 13,450.00 | 242.00 | 13,208.00 | 6 |
| 2025-06 | operations | 0.00 | 1,433.00 | -1,433.00 | 3 |
| 2025-06 | seasonal_products | 70,332.43 | 15,435.00 | 54,897.43 | 78 |
| 2025-07 | advisory | 14,900.00 | 0.00 | 14,900.00 | 4 |
| 2025-07 | core_services | 13,520.00 | 249.00 | 13,271.00 | 6 |
| 2025-07 | operations | 0.00 | 1,433.00 | -1,433.00 | 3 |
| 2025-07 | seasonal_products | 103,225.18 | 19,145.16 | 84,080.02 | 95 |
| 2025-08 | advisory | 10,850.00 | 0.00 | 10,850.00 | 4 |
| 2025-08 | core_services | 13,590.00 | 245.00 | 13,345.00 | 6 |
| 2025-08 | operations | 0.00 | 1,433.00 | -1,433.00 | 3 |
| 2025-08 | seasonal_products | 48,980.12 | 2,018.72 | 46,961.40 | 56 |

## Seasonal Pattern Summary
- Strongest income month: 2025-07
- Weakest income month: 2025-01
- Strongest net cashflow month: 2025-07
- Weakest net cashflow month: 2025-02
- Top business line by income: seasonal_products
- Top business line by net contribution: seasonal_products
- Seasonal products peak month: 2025-07
- Seasonal products peak income: 103,225.18

## Seasonal Demand by Month
| month | income | expenses | net_contribution | transaction_count | income_transaction_count | units_sold |
| --- | --- | --- | --- | --- | --- | --- |
| 2025-01 | 5,256.14 | 1,693.00 | 3,563.14 | 17 | 11 | 146.00 |
| 2025-02 | 7,100.16 | 1,777.65 | 5,322.51 | 19 | 13 | 195.00 |
| 2025-03 | 12,768.13 | 3,045.90 | 9,722.23 | 29 | 20 | 334.00 |
| 2025-04 | 22,592.44 | 6,099.60 | 16,492.84 | 41 | 29 | 554.00 |
| 2025-05 | 36,939.89 | 8,115.20 | 28,824.69 | 55 | 40 | 876.00 |
| 2025-06 | 70,332.43 | 15,435.00 | 54,897.43 | 78 | 58 | 1,540.00 |
| 2025-07 | 103,225.18 | 19,145.16 | 84,080.02 | 95 | 72 | 2,120.00 |
| 2025-08 | 48,980.12 | 2,018.72 | 46,961.40 | 56 | 48 | 1,076.00 |

## Seasonal Customer Segments
| customer_segment | income | transaction_count | units_sold | share_of_seasonal_income_percent |
| --- | --- | --- | --- | --- |
| peak_season_buyers | 145,991.13 | 106 | 3,084.00 | 47.52% |
| early_planners | 64,160.10 | 79 | 1,514.00 | 20.89% |
| event_planners | 48,063.14 | 58 | 1,167.00 | 15.65% |
| late_season_buyers | 39,809.84 | 44 | 872.00 | 12.96% |
| regional_retailers | 9,170.28 | 4 | 204.00 | 2.99% |

## Seasonal Product Mix
| product_or_service | income | transaction_count | units_sold | share_of_seasonal_income_percent |
| --- | --- | --- | --- | --- |
| Outdoor Bundle | 154,721.05 | 94 | 2,402.00 | 50.37% |
| Summer Party Kit | 106,196.33 | 97 | 2,288.00 | 34.57% |
| Water Balloons | 46,277.11 | 100 | 2,151.00 | 15.06% |

## Early Seasonal Demand Signals
- Seasonal peak month: 2025-07
- Seasonal peak income: 103,225.18
- Pre peak income: 154,989.19
- Pre peak transaction count: 171
- Pre peak units sold: 3645
- Pre peak income share of total seasonal income percent: 50.45%
- Pre peak income share of peak income percent: 150.15%
- Top pre peak customer segment: early_planners
- Top pre peak product or service: Outdoor Bundle
- Best non peak net contribution month: 2025-06
- Best non peak net contribution: 54,897.43
- Early demand signal: strong

## Expense Breakdown
| category | total_expenses | share_of_expenses_percent | transaction_count |
| --- | --- | --- | --- |
| inventory | 19,360.05 | 27.33% | 42 |
| facilities | 15,698.40 | 22.16% | 6 |
| contractors | 12,421.10 | 17.53% | 19 |
| marketing | 9,850.68 | 13.91% | 32 |
| rent | 9,600.00 | 13.55% | 8 |
| cloud_infrastructure | 1,855.00 | 2.62% | 8 |
| insurance | 1,480.00 | 2.09% | 8 |
| software | 384.00 | 0.54% | 8 |
| Uncategorized | 189.60 | 0.27% | 1 |

## Revenue Sources
| counterparty | total_income | share_of_income_percent | transaction_count |
| --- | --- | --- | --- |
| Stripe | 245,057.86 | 48.64% | 262 |
| Client B | 29,890.00 | 5.93% | 14 |
| Client D | 26,004.21 | 5.16% | 13 |
| Client F | 25,700.00 | 5.10% | 5 |
| Client A | 25,600.00 | 5.08% | 8 |
| Client K | 24,087.50 | 4.78% | 9 |
| Client I | 23,600.00 | 4.68% | 8 |
| Client H | 21,200.00 | 4.21% | 8 |
| Client G | 20,850.00 | 4.14% | 7 |
| Client E | 18,550.00 | 3.68% | 6 |
| Client J | 17,430.00 | 3.46% | 7 |
| Client C | 13,800.00 | 2.74% | 6 |
| Client L | 12,044.92 | 2.39% | 7 |

## Vendor Concentration
| counterparty | total_expenses | share_of_expenses_percent | transaction_count |
| --- | --- | --- | --- |
| Local Supplier | 35,248.05 | 49.76% | 49 |
| Freelance Designer | 12,421.10 | 17.53% | 19 |
| Meta Ads | 9,850.68 | 13.91% | 32 |
| Office Landlord | 9,600.00 | 13.55% | 8 |
| AWS | 1,855.00 | 2.62% | 8 |
| City Insurance Co | 1,480.00 | 2.09% | 8 |
| Google Workspace | 384.00 | 0.54% | 8 |

## Likely Recurring Payments
| counterparty | category | business_line | month_count | transaction_count | average_amount | min_amount | max_amount | amount_range | first_month | last_month |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Office Landlord | rent | operations | 8 | 8 | 1,200.00 | 1,200.00 | 1,200.00 | 0.00 | 2025-01 | 2025-08 |
| Freelance Designer | contractors | seasonal_products | 8 | 19 | 653.74 | 369.60 | 1,036.80 | 667.20 | 2025-01 | 2025-08 |
| Local Supplier | inventory | seasonal_products | 8 | 42 | 460.95 | 228.80 | 874.80 | 646.00 | 2025-01 | 2025-08 |
| Meta Ads | marketing | seasonal_products | 8 | 32 | 307.83 | 158.40 | 563.76 | 405.36 | 2025-01 | 2025-08 |
| AWS | cloud_infrastructure | core_services | 8 | 8 | 231.88 | 214.00 | 249.00 | 35.00 | 2025-01 | 2025-08 |
| City Insurance Co | insurance | operations | 8 | 8 | 185.00 | 185.00 | 185.00 | 0.00 | 2025-01 | 2025-08 |
| Google Workspace | software | operations | 8 | 8 | 48.00 | 48.00 | 48.00 | 0.00 | 2025-01 | 2025-08 |
| Local Supplier | facilities | seasonal_products | 4 | 6 | 2,616.40 | 1,980.00 | 3,353.40 | 1,373.40 | 2025-04 | 2025-07 |

## Large Transaction Candidates
| transaction_id | date | direction | counterparty | category | business_line | amount | group_threshold | reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TXN-0327 | 2025-07-13 | inflow | Client F | revenue | advisory | 5,900.00 | 3,985.29 | Amount is high compared with other transactions in the same direction/category group. |
| TXN-0236 | 2025-06-13 | inflow | Client F | revenue | advisory | 5,600.00 | 3,985.29 | Amount is high compared with other transactions in the same direction/category group. |
| TXN-0168 | 2025-05-13 | inflow | Client F | revenue | advisory | 5,400.00 | 3,985.29 | Amount is high compared with other transactions in the same direction/category group. |
| TXN-0113 | 2025-04-12 | inflow | Client F | revenue | advisory | 5,200.00 | 3,985.29 | Amount is high compared with other transactions in the same direction/category group. |
| TXN-0400 | 2025-07-26 | inflow | Client K | revenue | seasonal_products | 4,585.25 | 3,985.29 | Amount is high compared with other transactions in the same direction/category group. |
| TXN-0169 | 2025-05-14 | inflow | Client G | revenue | advisory | 4,200.00 | 3,985.29 | Amount is high compared with other transactions in the same direction/category group. |
| TXN-0394 | 2025-07-26 | inflow | Client K | revenue | seasonal_products | 4,075.78 | 3,985.29 | Amount is high compared with other transactions in the same direction/category group. |

## Revenue Concentration Notes
- Top counterparty `Stripe` represents 48.64% of total income.
- Top 3 counterparties represent 59.73% of total income.
- Income is concentrated in a single counterparty. This may be worth reviewing.

## Vendor Concentration Notes
- Top vendor `Local Supplier` represents 49.76% of total expenses.
- Top 3 vendors represent 81.20% of total expenses.
- Expenses are concentrated in one vendor. This may reflect normal supplier structure or a dependency worth reviewing.
- Expenses are concentrated in a small number of vendors. This may reflect normal supplier structure or a dependency worth reviewing.
