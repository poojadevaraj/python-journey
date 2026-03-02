#fifo
from collections import deque
class Queue:
    """Queue using deque (FIFO - First In First Out)"""
    def __init__(self):
        self._items = deque()
    def enqueue(self, item):
        """Add item to rear of queue"""
        self._items.append(item)
    def dequeue(self):
        """Remove and return front item"""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.popleft()
    def front(self):
        """Return front item without removing"""
        if self.is_empty():
            raise IndexError("Front from empty queue")
        return self._items[0]
    def is_empty(self):
        """Check if queue is empty"""
        return len(self._items) == 0
    def size(self):
        """Return size of queue"""
        return len(self._items)
    def __str__(self):
        return str(list(self._items))
# Usage
queue = Queue()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
print(queue.dequeue()) # 1
print(queue.front()) # 2