from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


TRANSACTION_COLUMNS = [
    "transaction_id",
    "date",
    "account",
    "description",
    "counterparty",
    "amount",
    "currency",
    "direction",
    "category",
    "payment_method",
    "business_line",
    "customer_segment",
    "product_or_service",
    "units",
]

PRODUCT_PRICES = {
    "Water Balloons": 19.50,
    "Summer Party Kit": 42.00,
    "Outdoor Bundle": 58.00,
}

MONTH_CONFIGS = [
    {
        "month": "2025-01",
        "aws_amount": 214.0,
        "seasonal_direct_orders": 10,
        "seasonal_wholesale_orders": 1,
        "seasonal_restock_events": 3,
        "seasonal_marketing_events": 2,
        "seasonal_contractors": 1,
        "seasonal_facilities": 0,
        "advisory_projects": [
            ("Client B", "Cashflow Planning Session", 1800.0),
            ("Client C", "Bookkeeping Cleanup", 1950.0),
            ("Client E", "Forecast Review", 2400.0),
        ],
    },
    {
        "month": "2025-02",
        "aws_amount": 218.0,
        "seasonal_direct_orders": 12,
        "seasonal_wholesale_orders": 1,
        "seasonal_restock_events": 3,
        "seasonal_marketing_events": 2,
        "seasonal_contractors": 1,
        "seasonal_facilities": 0,
        "advisory_projects": [
            ("Client B", "Sales Tax Filing Support", 2100.0),
            ("Client C", "Close Process Review", 2050.0),
            ("Client G", "Budget Reset Workshop", 2500.0),
        ],
    },
    {
        "month": "2025-03",
        "aws_amount": 223.0,
        "seasonal_direct_orders": 18,
        "seasonal_wholesale_orders": 2,
        "seasonal_restock_events": 4,
        "seasonal_marketing_events": 3,
        "seasonal_contractors": 2,
        "seasonal_facilities": 0,
        "advisory_projects": [
            ("Client E", "Quarterly Analytics Project", 3200.0),
            ("Client F", "Finance Operations Workshop", 3600.0),
            ("Client G", "Reporting Sprint", 2750.0),
            ("Client B", "Tax Planning Session", 2250.0),
        ],
    },
    {
        "month": "2025-04",
        "aws_amount": 229.0,
        "seasonal_direct_orders": 26,
        "seasonal_wholesale_orders": 3,
        "seasonal_restock_events": 5,
        "seasonal_marketing_events": 4,
        "seasonal_contractors": 2,
        "seasonal_facilities": 1,
        "advisory_projects": [
            ("Client C", "Tax Planning Session", 2300.0),
            ("Client F", "Enterprise Workshop", 5200.0),
            ("Client E", "Margin Review", 3100.0),
            ("Client G", "Pricing Review", 2600.0),
        ],
    },
    {
        "month": "2025-05",
        "aws_amount": 235.0,
        "seasonal_direct_orders": 36,
        "seasonal_wholesale_orders": 4,
        "seasonal_restock_events": 6,
        "seasonal_marketing_events": 5,
        "seasonal_contractors": 3,
        "seasonal_facilities": 1,
        "advisory_projects": [
            ("Client B", "Q2 Cleanup Advisory", 2400.0),
            ("Client C", "Financial Controls Session", 2350.0),
            ("Client F", "Leadership Planning Workshop", 5400.0),
            ("Client G", "Financial Planning Sprint", 4200.0),
        ],
    },
    {
        "month": "2025-06",
        "aws_amount": 242.0,
        "seasonal_direct_orders": 52,
        "seasonal_wholesale_orders": 6,
        "seasonal_restock_events": 8,
        "seasonal_marketing_events": 6,
        "seasonal_contractors": 4,
        "seasonal_facilities": 2,
        "advisory_projects": [
            ("Client C", "Quarterly Tax Review", 2550.0),
            ("Client E", "Forecast Adjustment Review", 3300.0),
            ("Client F", "Revenue Operations Workshop", 5600.0),
            ("Client G", "Board Prep Session", 2900.0),
        ],
    },
    {
        "month": "2025-07",
        "aws_amount": 249.0,
        "seasonal_direct_orders": 64,
        "seasonal_wholesale_orders": 8,
        "seasonal_restock_events": 9,
        "seasonal_marketing_events": 7,
        "seasonal_contractors": 5,
        "seasonal_facilities": 2,
        "advisory_projects": [
            ("Client B", "Cash Reserve Planning", 2500.0),
            ("Client E", "Executive Dashboard Review", 3400.0),
            ("Client F", "Enterprise Finance Session", 5900.0),
            ("Client G", "Scenario Planning Sprint", 3100.0),
        ],
    },
    {
        "month": "2025-08",
        "aws_amount": 245.0,
        "seasonal_direct_orders": 44,
        "seasonal_wholesale_orders": 4,
        "seasonal_restock_events": 4,
        "seasonal_marketing_events": 3,
        "seasonal_contractors": 1,
        "seasonal_facilities": 0,
        "advisory_projects": [
            ("Client B", "Operations Planning Session", 2300.0),
            ("Client C", "Quarterly Tax Review", 2600.0),
            ("Client E", "Budget Reforecast", 3150.0),
            ("Client G", "Planning Reset Workshop", 2800.0),
        ],
    },
]

CORE_RETAINER_CLIENTS = [
    ("Client A", 3200.0),
    ("Client H", 2650.0),
    ("Client I", 2950.0),
]

CORE_PROJECT_CLIENTS = [
    ("Client B", "Landing Page Refresh", 1850.0),
    ("Client J", "Search Optimization Sprint", 2250.0),
]


@dataclass
class TransactionFactory:
    next_id: int = 1

    def create(
        self,
        *,
        date: str,
        description: str,
        counterparty: str,
        amount: float,
        direction: str,
        category: str | None,
        payment_method: str,
        business_line: str,
        customer_segment: str = "",
        product_or_service: str = "",
        units: int | None = None,
    ) -> dict[str, object]:
        transaction = {
            "transaction_id": f"TXN-{self.next_id:04d}",
            "date": date,
            "account": "Main Checking",
            "description": description,
            "counterparty": counterparty,
            "amount": round(float(amount), 2),
            "currency": "USD",
            "direction": direction,
            "category": category if category is not None else "",
            "payment_method": payment_method,
            "business_line": business_line,
            "customer_segment": customer_segment,
            "product_or_service": product_or_service,
            "units": units,
        }
        self.next_id += 1
        return transaction


def _month_name(month: str) -> str:
    return pd.Timestamp(f"{month}-01").strftime("%B")


def _generate_recurring_costs(
    factory: TransactionFactory, month: str, aws_amount: float
) -> list[dict[str, object]]:
    month_name = _month_name(month)
    return [
        factory.create(
            date=f"{month}-02",
            description=f"Office rent {month_name}",
            counterparty="Office Landlord",
            amount=1200.0,
            direction="outflow",
            category="rent",
            payment_method="bank_transfer",
            business_line="operations",
        ),
        factory.create(
            date=f"{month}-03",
            description="Workspace subscription",
            counterparty="Google Workspace",
            amount=48.0,
            direction="outflow",
            category="software",
            payment_method="card",
            business_line="operations",
        ),
        factory.create(
            date=f"{month}-04",
            description="Cloud hosting",
            counterparty="AWS",
            amount=aws_amount,
            direction="outflow",
            category="cloud_infrastructure",
            payment_method="card",
            business_line="core_services",
        ),
        factory.create(
            date=f"{month}-05",
            description="Business insurance",
            counterparty="City Insurance Co",
            amount=185.0,
            direction="outflow",
            category="insurance",
            payment_method="bank_transfer",
            business_line="operations",
        ),
    ]


def _generate_core_retainers(
    factory: TransactionFactory, month: str
) -> list[dict[str, object]]:
    transactions: list[dict[str, object]] = []
    for offset, (client, amount) in enumerate(CORE_RETAINER_CLIENTS, start=1):
        transactions.append(
            factory.create(
                date=f"{month}-{offset:02d}",
                description=f"{_month_name(month)} website retainer",
                counterparty=client,
                amount=amount,
                direction="inflow",
                category="revenue",
                payment_method="bank_transfer",
                business_line="core_services",
                customer_segment="small_business_retainer",
                product_or_service="Website Retainer",
                units=1,
            )
        )
    return transactions


def _generate_core_projects(
    factory: TransactionFactory, month: str
) -> list[dict[str, object]]:
    transactions: list[dict[str, object]] = []
    for offset, (client, service_name, amount) in enumerate(CORE_PROJECT_CLIENTS, start=6):
        month_index = int(month[-2:])
        transactions.append(
            factory.create(
                date=f"{month}-{offset:02d}",
                description=service_name,
                counterparty=client,
                amount=amount + month_index * 35 + offset * 10,
                direction="inflow",
                category="revenue",
                payment_method="bank_transfer",
                business_line="core_services",
                customer_segment="regional_clients",
                product_or_service=service_name,
                units=1,
            )
        )
    return transactions


def _generate_advisory_revenue(
    factory: TransactionFactory, month: str, projects: list[tuple[str, str, float]]
) -> list[dict[str, object]]:
    transactions: list[dict[str, object]] = []
    for offset, (client, service_name, amount) in enumerate(projects, start=11):
        segment = "finance_review" if client in {"Client C", "Client E"} else "growth_stage_clients"
        if client == "Client B":
            segment = "regional_clients"
        if client == "Client F":
            segment = "enterprise_clients"

        transactions.append(
            factory.create(
                date=f"{month}-{offset:02d}",
                description=service_name,
                counterparty=client,
                amount=amount,
                direction="inflow",
                category="revenue",
                payment_method="bank_transfer",
                business_line="advisory",
                customer_segment=segment,
                product_or_service=service_name,
                units=1,
            )
        )
    return transactions


def _seasonal_segment(month: str, order_index: int, wholesale: bool = False) -> str:
    month_number = int(month[-2:])
    if month_number <= 2:
        return "early_planners" if order_index % 3 else "event_planners"
    if month_number <= 5:
        return "early_planners" if order_index % 4 else "event_planners"
    if month_number in {6, 7}:
        if wholesale:
            return "peak_season_buyers"
        return "peak_season_buyers" if order_index % 5 else "event_planners"
    return "late_season_buyers" if not wholesale else "regional_retailers"


def _seasonal_product(order_index: int) -> str:
    products = ["Water Balloons", "Summer Party Kit", "Outdoor Bundle"]
    return products[order_index % len(products)]


def _seasonal_units(month: str, order_index: int, wholesale: bool = False) -> int:
    month_factor = {
        "2025-01": 8,
        "2025-02": 9,
        "2025-03": 10,
        "2025-04": 12,
        "2025-05": 14,
        "2025-06": 18,
        "2025-07": 20,
        "2025-08": 15,
    }[month]
    if wholesale:
        return month_factor * 3 + (order_index % 4) * 4
    return month_factor + (order_index % 6) * 2


def _seasonal_amount(product: str, units: int, month: str, wholesale: bool = False) -> float:
    month_multiplier = {
        "2025-01": 0.92,
        "2025-02": 0.95,
        "2025-03": 0.98,
        "2025-04": 1.03,
        "2025-05": 1.08,
        "2025-06": 1.16,
        "2025-07": 1.22,
        "2025-08": 1.12,
    }[month]
    channel_multiplier = 0.9 if wholesale else 1.0
    return units * PRODUCT_PRICES[product] * month_multiplier * channel_multiplier


def _generate_seasonal_revenue(
    factory: TransactionFactory,
    month: str,
    direct_orders: int,
    wholesale_orders: int,
) -> list[dict[str, object]]:
    transactions: list[dict[str, object]] = []

    for order_index in range(direct_orders):
        product = _seasonal_product(order_index)
        units = _seasonal_units(month, order_index)
        amount = _seasonal_amount(product, units, month)
        day = 15 + (order_index % 10)
        transactions.append(
            factory.create(
                date=f"{month}-{day:02d}",
                description=f"{product} order",
                counterparty="Stripe",
                amount=amount,
                direction="inflow",
                category="revenue",
                payment_method="card_payout",
                business_line="seasonal_products",
                customer_segment=_seasonal_segment(month, order_index),
                product_or_service=product,
                units=units,
            )
        )

    wholesale_counterparties = ["Client D", "Client K", "Client L"]
    for order_index in range(wholesale_orders):
        product = _seasonal_product(order_index + direct_orders)
        units = _seasonal_units(month, order_index, wholesale=True)
        amount = _seasonal_amount(product, units, month, wholesale=True)
        day = 25 + (order_index % 3)
        transactions.append(
            factory.create(
                date=f"{month}-{day:02d}",
                description=f"{product} wholesale order",
                counterparty=wholesale_counterparties[order_index % len(wholesale_counterparties)],
                amount=amount,
                direction="inflow",
                category="revenue",
                payment_method="bank_transfer",
                business_line="seasonal_products",
                customer_segment=_seasonal_segment(month, order_index, wholesale=True),
                product_or_service=product,
                units=units,
            )
        )

    return transactions


def _generate_seasonal_expenses(
    factory: TransactionFactory,
    month: str,
    restock_events: int,
    marketing_events: int,
    contractor_events: int,
    facilities_events: int,
) -> list[dict[str, object]]:
    transactions: list[dict[str, object]] = []
    month_scale = {
        "2025-01": 1.0,
        "2025-02": 1.05,
        "2025-03": 1.1,
        "2025-04": 1.2,
        "2025-05": 1.28,
        "2025-06": 1.5,
        "2025-07": 1.62,
        "2025-08": 0.88,
    }[month]

    for index in range(restock_events):
        amount = (260 + index * 35) * month_scale
        day = 7 + (index % 8)
        transactions.append(
            factory.create(
                date=f"{month}-{day:02d}",
                description="Packaging and inventory restock",
                counterparty="Local Supplier",
                amount=amount,
                direction="outflow",
                category="inventory",
                payment_method="bank_transfer",
                business_line="seasonal_products",
            )
        )

    for index in range(marketing_events):
        amount = (180 + index * 28) * month_scale
        day = 12 + (index % 7)
        transactions.append(
            factory.create(
                date=f"{month}-{day:02d}",
                description="Seasonal ad campaign",
                counterparty="Meta Ads",
                amount=amount,
                direction="outflow",
                category="marketing",
                payment_method="card",
                business_line="seasonal_products",
            )
        )

    for index in range(contractor_events):
        amount = (420 + index * 55) * month_scale
        day = 19 + (index % 5)
        transactions.append(
            factory.create(
                date=f"{month}-{day:02d}",
                description="Seasonal contractor support",
                counterparty="Freelance Designer",
                amount=amount,
                direction="outflow",
                category="contractors",
                payment_method="bank_transfer",
                business_line="seasonal_products",
            )
        )

    for index in range(facilities_events):
        amount = (1650 + index * 420) * month_scale
        day = 26 + index
        transactions.append(
            factory.create(
                date=f"{month}-{day:02d}",
                description="Temporary seasonal storage",
                counterparty="Local Supplier",
                amount=amount,
                direction="outflow",
                category="facilities",
                payment_method="bank_transfer",
                business_line="seasonal_products",
            )
        )

    return transactions


def _inject_data_issues(dataframe: pd.DataFrame) -> pd.DataFrame:
    issue_frame = dataframe.copy()

    duplicate_source = issue_frame.index[14]
    duplicate_target = issue_frame.index[-1]
    issue_frame.loc[duplicate_target, "transaction_id"] = issue_frame.loc[
        duplicate_source, "transaction_id"
    ]

    missing_category_index = issue_frame.index[37]
    issue_frame.loc[missing_category_index, "category"] = ""
    issue_frame.loc[missing_category_index, "description"] = "Studio supplies restock"
    issue_frame.loc[missing_category_index, "counterparty"] = "Local Supplier"
    issue_frame.loc[missing_category_index, "business_line"] = "operations"
    issue_frame.loc[missing_category_index, "direction"] = "outflow"
    issue_frame.loc[missing_category_index, "amount"] = 189.60
    issue_frame.loc[missing_category_index, "payment_method"] = "card"
    issue_frame.loc[missing_category_index, "customer_segment"] = ""
    issue_frame.loc[missing_category_index, "product_or_service"] = ""
    issue_frame.loc[missing_category_index, "units"] = None

    return issue_frame


def generate_synthetic_transactions() -> pd.DataFrame:
    """Return a deterministic scenario-based synthetic dataset for January-August 2025."""
    factory = TransactionFactory()
    transactions: list[dict[str, object]] = []

    for config in MONTH_CONFIGS:
        month = config["month"]
        transactions.extend(_generate_core_retainers(factory, month))
        transactions.extend(_generate_recurring_costs(factory, month, config["aws_amount"]))
        transactions.extend(_generate_core_projects(factory, month))
        transactions.extend(_generate_advisory_revenue(factory, month, config["advisory_projects"]))
        transactions.extend(
            _generate_seasonal_revenue(
                factory,
                month,
                config["seasonal_direct_orders"],
                config["seasonal_wholesale_orders"],
            )
        )
        transactions.extend(
            _generate_seasonal_expenses(
                factory,
                month,
                config["seasonal_restock_events"],
                config["seasonal_marketing_events"],
                config["seasonal_contractors"],
                config["seasonal_facilities"],
            )
        )

    dataframe = pd.DataFrame(transactions, columns=TRANSACTION_COLUMNS)
    dataframe["date"] = pd.to_datetime(dataframe["date"])
    dataframe = _inject_data_issues(dataframe)
    return dataframe.sort_values(["date", "transaction_id"], kind="mergesort", ignore_index=True)
