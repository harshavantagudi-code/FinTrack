
from expense_manager import *

# Initialize CSV
initialize_storage()

# Generate sample transactions
# generate_sample_expenses()

# Display all expenses
print("\n--- ALL EXPENSES ---")

df = get_expenses()

print(df.to_string(index=False))

print("\nTotal transactions:", len(df))

# Add a new expense
print("\n--- ADD EXPENSE ---")

transaction_id = add_expense(
    "2026-12-03",
    250,
    "Food",
    "Lunch",
    "UPI"
)

print("Added successfully:", transaction_id)

# Display updated total
print("Total transactions:", len(get_expenses()))

# Search transaction
print("\n--- SEARCH EXPENSE ---")

result = get_expense_by_id(transaction_id)

print(result)

# Update transaction
print("\n--- UPDATE EXPENSE ---")

update_expense(
    transaction_id,
    "2026-12-03",
    350,
    "Food",
    "Dinner",
    "UPI"
)

print("Expense updated successfully!")

# Delete transaction
print("\n--- DELETE EXPENSE ---")

delete_expense(transaction_id)

print("Expense deleted successfully!")

print("\nFinal transaction count:", len(get_expenses()))