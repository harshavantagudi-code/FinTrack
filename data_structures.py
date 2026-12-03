
class Stack:
    """Last In, First Out (LIFO) structure for undo operations."""

    def __init__(self):
        self.items = []

    def push(self, action):
        self.items.append(action)

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


class Queue:
    """First In, First Out (FIFO) structure for pending expenses."""

    def __init__(self):
        self.items = []

    def enqueue(self, expense):
        self.items.append(expense)

    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop(0)

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)
