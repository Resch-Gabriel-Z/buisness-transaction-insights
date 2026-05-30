from __future__ import annotations

from typing import Any

import pandas as pd


def _normalized_direction(dataframe: pd.DataFrame) -> pd.Series:
    if "direction" not in dataframe.columns:
        return pd.Series("", index=dataframe.index, dtype="string")
    return dataframe["direction"].fillna("").astype(str).str.strip().str.lower()


def _normalized_category(dataframe: pd.DataFrame) -> pd.Series:
    if "category" not in dataframe.columns:
        return pd.Series("Uncategorized", index=dataframe.index, dtype="string")

    category = dataframe["category"].fillna("").astype(str).str.strip()
    return category.mask(category.eq(""), "Uncategorized")


def cashflow_summary(dataframe: pd.DataFrame) -> dict[str, Any]:
    """Return core income and expense totals based on direction and positive amounts."""
    directions = _normalized_direction(dataframe)
    income = dataframe.loc[directions.eq("inflow"), "amount"]
    expenses = dataframe.loc[directions.eq("outflow"), "amount"]

    total_income = float(income.sum())
    total_expenses = float(expenses.sum())

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "net_cashflow": total_income - total_expenses,
        "transaction_count": int(len(dataframe)),
        "income_transaction_count": int(len(income)),
        "expense_transaction_count": int(len(expenses)),
        "average_income_transaction": float(income.mean()) if not income.empty else 0.0,
        "average_expense_transaction": float(expenses.mean()) if not expenses.empty else 0.0,
    }


def monthly_cashflow(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Aggregate monthly income, expenses, net cashflow, and transaction counts."""
    if dataframe.empty:
        return pd.DataFrame(
            columns=["month", "income", "expenses", "net_cashflow", "transaction_count"]
        )

    working = dataframe.copy()
    working["month"] = pd.to_datetime(working["date"]).dt.strftime("%Y-%m")
    directions = _normalized_direction(working)

    monthly = (
        working.assign(
            income_amount=working["amount"].where(directions.eq("inflow"), 0.0),
            expense_amount=working["amount"].where(directions.eq("outflow"), 0.0),
        )
        .groupby("month", sort=True, as_index=False)
        .agg(
            income=("income_amount", "sum"),
            expenses=("expense_amount", "sum"),
            transaction_count=("month", "size"),
        )
    )
    monthly["net_cashflow"] = monthly["income"] - monthly["expenses"]

    return monthly[
        ["month", "income", "expenses", "net_cashflow", "transaction_count"]
    ].sort_values("month", ascending=True, kind="mergesort", ignore_index=True)


def expense_breakdown(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Return expense totals and shares by category."""
    directions = _normalized_direction(dataframe)
    expenses = dataframe.loc[directions.eq("outflow")].copy()

    if expenses.empty:
        return pd.DataFrame(
            columns=[
                "category",
                "total_expenses",
                "share_of_expenses_percent",
                "transaction_count",
            ]
        )

    expenses["category"] = _normalized_category(expenses)
    total_expenses = float(expenses["amount"].sum())

    breakdown = (
        expenses.groupby("category", as_index=False)
        .agg(total_expenses=("amount", "sum"), transaction_count=("amount", "size"))
        .sort_values("total_expenses", ascending=False, kind="mergesort", ignore_index=True)
    )
    breakdown["share_of_expenses_percent"] = (
        breakdown["total_expenses"] / total_expenses * 100
    )
    return breakdown[
        ["category", "total_expenses", "share_of_expenses_percent", "transaction_count"]
    ]


def revenue_sources(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Return revenue totals and shares by inflow counterparty."""
    directions = _normalized_direction(dataframe)
    revenue = dataframe.loc[directions.eq("inflow")].copy()

    if revenue.empty:
        return pd.DataFrame(
            columns=[
                "counterparty",
                "total_income",
                "share_of_income_percent",
                "transaction_count",
            ]
        )

    total_income = float(revenue["amount"].sum())
    sources = (
        revenue.groupby("counterparty", as_index=False)
        .agg(total_income=("amount", "sum"), transaction_count=("amount", "size"))
        .sort_values("total_income", ascending=False, kind="mergesort", ignore_index=True)
    )
    sources["share_of_income_percent"] = sources["total_income"] / total_income * 100
    return sources[
        ["counterparty", "total_income", "share_of_income_percent", "transaction_count"]
    ]


def vendor_concentration(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Return expense totals and shares by outflow counterparty."""
    directions = _normalized_direction(dataframe)
    vendors = dataframe.loc[directions.eq("outflow")].copy()

    if vendors.empty:
        return pd.DataFrame(
            columns=[
                "counterparty",
                "total_expenses",
                "share_of_expenses_percent",
                "transaction_count",
            ]
        )

    total_expenses = float(vendors["amount"].sum())
    concentration = (
        vendors.groupby("counterparty", as_index=False)
        .agg(total_expenses=("amount", "sum"), transaction_count=("amount", "size"))
        .sort_values("total_expenses", ascending=False, kind="mergesort", ignore_index=True)
    )
    concentration["share_of_expenses_percent"] = (
        concentration["total_expenses"] / total_expenses * 100
    )
    return concentration[
        [
            "counterparty",
            "total_expenses",
            "share_of_expenses_percent",
            "transaction_count",
        ]
    ]
