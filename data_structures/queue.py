"""
queue.py

Demonstrates two implementations of a queue (FIFO):
1. Using collections.deque (recommended for production)
2. Using a custom class with a Python list (educational)

Supported operations:
- enqueue: Add item to the rear
- dequeue: Remove item from the front
- peek: View the front item
- is_empty: Check if the queue is empty
"""

from collections import deque

# 1. Recommended: Queue using deque
def deque_example():
    print("Queue using deque:")
    q = deque()

    q.append("A")
    q.append("B")
    q.append("C")
    print("Initial queue:", list(q))

    print("Dequeued:", q.popleft())
    print("After dequeue:", list(q))
    print("Front item:", q[0])
    print()


# 2. Manual implementation with a list
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        """
        Add an item to the end of the queue.
        """
        self.items.append(item)

    def dequeue(self):
        """
        Remove and return the item from the front of the queue.
        """
        if not self.is_empty():
            return self.items.pop(0)

    def peek(self):
        """
        Return the item at the front without removing it.
        """
        if not self.is_empty():
            return self.items[0]

    def is_empty(self):
        """
        Check if the queue is empty.
        """
        return len(self.items) == 0

    def __str__(self):
        return " -> ".join(map(str, self.items)) + " -> None"


def list_queue_example():
    print("Queue using custom class:")
    q = Queue()
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    print("Queue:", q)

    print("Dequeued:", q.dequeue())
    print("Queue after dequeue:", q)
    print("Peek:", q.peek())
    print()


if __name__ == "__main__":
    deque_example()
    list_queue_example()
