"""
stack.py

Demonstrates two ways to implement a LIFO stack:
1. Using Python's built-in list
2. Using a custom Stack class

Supported operations:
- push: Add item to the top
- pop: Remove item from the top
- peek: View the top item
- is_empty: Check if the stack is empty
"""

# 1. Stack using Python list
def list_stack_example():
    print("Stack using list:")
    stack = []

    # Push
    stack.append(1)
    stack.append(2)
    stack.append(3)
    print("Stack:", stack)

    # Pop
    top = stack.pop()
    print("Popped:", top)
    print("Stack after pop:", stack)

    # Peek
    if stack:
        print("Top element:", stack[-1])
    print()


# 2. Stack using custom class
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        """
        Adds an item to the top of the stack.
        """
        self.items.append(item)

    def pop(self):
        """
        Removes and returns the item from the top of the stack.
        """
        if not self.is_empty():
            return self.items.pop()

    def peek(self):
        """
        Returns the top item without removing it.
        """
        if not self.is_empty():
            return self.items[-1]

    def is_empty(self):
        """
        Checks if the stack is empty.
        """
        return len(self.items) == 0

    def __str__(self):
        return " <- ".join(map(str, reversed(self.items))) + " <- top"


def class_stack_example():
    print("Stack using custom class:")
    s = Stack()
    s.push("A")
    s.push("B")
    s.push("C")
    print("Stack:", s)

    print("Popped:", s.pop())
    print("Stack after pop:", s)

    print("Peek:", s.peek())
    print()


if __name__ == "__main__":
    list_stack_example()
    class_stack_example()
