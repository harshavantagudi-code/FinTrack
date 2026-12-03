
from data_structures import Stack, Queue
from algorithms import merge_sort, linear_search


# Test Stack
print("===== STACK TEST =====")

stack = Stack()
stack.push("Add Expense")
stack.push("Update Expense")

print("Removed action:", stack.pop())
print("Stack size:", stack.size())


# Test Queue
print("\n===== QUEUE TEST =====")

queue = Queue()
queue.enqueue("Expense 1")
queue.enqueue("Expense 2")

print("Processed:", queue.dequeue())
print("Queue size:", queue.size())


# Test Merge Sort
print("\n===== MERGE SORT TEST =====")

expenses = [
    {"Transaction_ID": "T1", "Amount": 500},
    {"Transaction_ID": "T2", "Amount": 100},
    {"Transaction_ID": "T3", "Amount": 300}
]

sorted_expenses = merge_sort(expenses)

for expense in sorted_expenses:
    print(expense)


# Test Linear Search
print("\n===== LINEAR SEARCH TEST =====")

result = linear_search(expenses, "T2")
print("Search result:", result)
