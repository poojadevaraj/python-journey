#lifo
class Stack:
    """Stack using list (LIFO - Last In First Out)"""
    def __init__(self):
        self._items = []
    def push(self, item):
        """Add item to top of stack"""
        self._items.append(item)
    def pop(self):
        """Remove and return top item"""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()
    def peek(self):
        """Return top item without removing"""
        if self.is_empty():
            raise IndexError("Peek from empty stack")
        return self._items[-1]
    def is_empty(self):
        """Check if stack is empty"""
        return len(self._items) == 0
    def size(self):
        """Return size of stack"""
        return len(self._items)
    def __str__(self):
        return str(self._items)
# Usage
stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
print(stack.pop()) # 3
print(stack.peek()) # 2