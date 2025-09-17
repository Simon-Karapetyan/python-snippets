"""
linked_list.py

Implements a basic singly linked list with methods to add, remove, and traverse nodes.

Operations:
- append(value): Add node at the end
- prepend(value): Add node at the beginning
- delete(value): Remove the first node with the given value
- print_list(): Print all node values in order
"""

class Node:
    """
    Represents a node in the linked list.
    """
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    """
    A simple singly linked list.
    """
    def __init__(self):
        self.head = None

    def append(self, value):
        """
        Adds a new node with the given value at the end of the list.
        """
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def prepend(self, value):
        """
        Adds a new node with the given value at the beginning of the list.
        """
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def delete(self, value):
        """
        Deletes the first node found with the specified value.
        """
        current = self.head

        if not current:
            return

        if current.value == value:
            self.head = current.next
            return

        while current.next:
            if current.next.value == value:
                current.next = current.next.next
                return
            current = current.next

    def print_list(self):
        """
        Prints the linked list values in order.
        """
        current = self.head
        while current:
            print(current.value, end=" -> ")
            current = current.next
        print("None")


if __name__ == "__main__":
    # Demo usage
    ll = LinkedList()
    ll.append(10)
    ll.append(20)
    ll.prepend(5)
    ll.append(30)
    ll.print_list()  # Output: 5 -> 10 -> 20 -> 30 -> None

    ll.delete(20)
    ll.print_list()  # Output: 5 -> 10 -> 30 -> None

    ll.delete(5)
    ll.print_list()  # Output: 10 -> 30 -> None
