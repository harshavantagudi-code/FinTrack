
from expense_manager import initialize_storage, get_expenses

from analytics import (
    get_total_expenses,
    get_average_daily_expense,
    get_daily_expenses,
    get_weekly_expenses,
    get_monthly_expenses,
    get_category_expenses,
    get_highest_expense,
    get_lowest_expense,
    get_budget_status,
    get_savings
)

initialize_storage()

expenses = get_expenses()

print("\n========== FINTRACK ANALYTICS ==========")

print("\nTotal Expenses:")
print("₹", get_total_expenses(expenses))

print("\nAverage Daily Expenses:")
print("₹", get_average_daily_expense(expenses))

print("\nDaily Expenses:")
print(get_daily_expenses(expenses))

print("\nWeekly Expenses:")
print(get_weekly_expenses(expenses))

print("\nMonthly Expenses:")
print(get_monthly_expenses(expenses))

print("\nCategory-wise Expenses:")
print(get_category_expenses(expenses))

print("\nHighest Expense:")
print(get_highest_expense(expenses))

print("\nLowest Expense:")
print(get_lowest_expense(expenses))

print("\nMonthly Budget Status:")
print(get_budget_status(expenses, 10000))

print("\nSavings Calculation:")
print(get_savings(25000, expenses))

print("\n========== ANALYTICS COMPLETE ==========")