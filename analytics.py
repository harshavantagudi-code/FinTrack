
import pandas as pd
import numpy as np


def prepare_data(expenses):
    """Prepare expense data for analysis."""

    df = expenses.copy()

    if df.empty:
        return df

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

    df = df.dropna(subset=["Date", "Amount"])

    return df


def get_total_expenses(expenses):
    df = prepare_data(expenses)

    if df.empty:
        return 0.0

    return float(np.sum(df["Amount"].to_numpy()))


def get_average_daily_expense(expenses):
    df = prepare_data(expenses)

    if df.empty:
        return 0.0

    daily = df.groupby(df["Date"].dt.date)["Amount"].sum()

    return float(np.mean(daily.to_numpy())) if len(daily) else 0.0


def get_daily_expenses(expenses):
    df = prepare_data(expenses)

    if df.empty:
        return pd.DataFrame(columns=["Date", "Amount"])

    result = (
        df.groupby(df["Date"].dt.date)["Amount"]
        .sum()
        .reset_index()
    )

    result.columns = ["Date", "Amount"]

    return result


def get_weekly_expenses(expenses):
    df = prepare_data(expenses)

    if df.empty:
        return pd.DataFrame(columns=["Week", "Amount"])

    df["Week"] = df["Date"].dt.to_period("W").astype(str)

    return (
        df.groupby("Week")["Amount"]
        .sum()
        .reset_index()
    )


def get_monthly_expenses(expenses):
    df = prepare_data(expenses)

    if df.empty:
        return pd.DataFrame(columns=["Month", "Amount"])

    df["Month"] = df["Date"].dt.to_period("M").astype(str)

    return (
        df.groupby("Month")["Amount"]
        .sum()
        .reset_index()
    )


def get_category_expenses(expenses):
    df = prepare_data(expenses)

    if df.empty:
        return pd.DataFrame(columns=["Category", "Amount"])

    return (
        df.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )


def get_highest_expense(expenses):
    df = prepare_data(expenses)

    if df.empty:
        return None

    return df.loc[df["Amount"].idxmax()].to_dict()


def get_lowest_expense(expenses):
    df = prepare_data(expenses)

    if df.empty:
        return None

    return df.loc[df["Amount"].idxmin()].to_dict()


def get_budget_status(expenses, monthly_budget):
    df = prepare_data(expenses)

    current_month = pd.Timestamp.today().to_period("M")

    if df.empty:
        spending = 0.0
    else:
        spending = float(
            df.loc[
                df["Date"].dt.to_period("M") == current_month,
                "Amount"
            ].sum()
        )

    remaining = float(monthly_budget) - spending

    return {
        "monthly_budget": float(monthly_budget),
        "monthly_spending": spending,
        "remaining": remaining,
        "overspent": remaining < 0
    }


def get_savings(income, expenses):
    """Calculate savings from manually entered income."""

    total_expenses = get_total_expenses(expenses)

    income = float(income)

    return {
        "income": income,
        "expenses": total_expenses,
        "savings": income - total_expenses
    }
