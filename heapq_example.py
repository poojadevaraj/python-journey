#Heaps are efficient for finding smallest/largest elements
import heapq
numbers = [1,4,5,2,3]
heapq.heapify(numbers)
print(numbers)

heapq.heappush(numbers, 0)
print(numbers)

smallest = heapq.heappop(numbers)
print(smallest)

nums = [5, 7, 9, 1, 3, 4, 6, 8, 2]
print(heapq.nsmallest(3, nums))
print(heapq.nlargest(3, nums))

# Priority Queue using heap
class PriorityQueue:
    def __init__(self):
        self._queue = []
        self._index = 0
    def push(self, item, priority):
        # Negative priority for max heap behavior
        heapq.heappush(self._queue, (priority, self._index, item))
        self._index += 1
    def pop(self):
        if self._queue:
            return heapq.heappop(self._queue)[-1]
        raise IndexError("Pop from empty queue")
# Usage
pq = PriorityQueue()
pq.push("Task 1", 3)
pq.push("Task 2", 1) # Higher priority (lower number)
pq.push("Task 3", 2)
print(pq.pop()) # Task 2 (priority 1)
print(pq.pop()) # Task 3 (priority 2)