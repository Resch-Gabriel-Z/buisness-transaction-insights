"""Core package for business transaction insight reporting."""

__version__ = "1.0.0"

from .analysis import (
    business_line_summary,
    cashflow_summary,
    early_seasonal_demand_summary,
    expense_breakdown,
    month_over_month_cashflow,
    monthly_cashflow,
    monthly_business_line_cashflow,
    revenue_sources,
    seasonal_demand_by_month,
    seasonal_product_summary,
    seasonal_pattern_summary,
    seasonal_segment_summary,
    vendor_concentration,
)
from .data_quality import data_quality_notes
from .loader import load_transactions
from .report import generate_basic_report, save_report
from .synthetic_data import generate_synthetic_transactions
from .transaction_insights import (
    large_transaction_candidates,
    likely_recurring_payments,
    revenue_concentration_notes,
    vendor_concentration_notes,
)

__all__ = [
    "cashflow_summary",
    "business_line_summary",
    "data_quality_notes",
    "early_seasonal_demand_summary",
    "expense_breakdown",
    "generate_basic_report",
    "large_transaction_candidates",
    "likely_recurring_payments",
    "load_transactions",
    "month_over_month_cashflow",
    "monthly_cashflow",
    "monthly_business_line_cashflow",
    "revenue_sources",
    "revenue_concentration_notes",
    "save_report",
    "seasonal_demand_by_month",
    "seasonal_product_summary",
    "generate_synthetic_transactions",
    "seasonal_pattern_summary",
    "seasonal_segment_summary",
    "vendor_concentration_notes",
    "vendor_concentration",
]
