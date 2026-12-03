
from data_structures import Stack, Queue

# Test Stack
print("===== STACK TEST =====")

undo_stack = Stack()

undo_stack.push("Added Food Expense")
undo_stack.push("Added Travel Expense")
undo_stack.push("Deleted Shopping Expense")

print("Last action:", undo_stack.pop())
print("Next action:", undo_stack.pop())


# Test Queue
print("\n===== QUEUE TEST =====")

pending_queue = Queue()

pending_queue.enqueue("Food Expense")
pending_queue.enqueue("Travel Expense")
pending_queue.enqueue("Shopping Expense")

print("Queue size:", pending_queue.size())

print("Processing:", pending_queue.dequeue())
print("Processing:", pending_queue.dequeue())

print("Remaining items:", pending_queue.size())
