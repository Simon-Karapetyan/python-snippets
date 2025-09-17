"""
binary_tree.py

Defines a basic binary tree structure with insert functionality and common
tree traversal methods: in-order, pre-order, and post-order.
"""


class Node:
    """
    Represents a node in the binary tree.
    """

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinaryTree:
    """
    A simple binary search tree (BST) with insert and traversal methods.
    """

    def __init__(self):
        self.root = None

    def insert(self, value):
        """
        Inserts a value into the binary search tree.

        Args:
            value: The value to insert.
        """
        if not self.root:
            self.root = Node(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, current: Node, value):
        if value < current.value:
            if current.left:
                self._insert_recursive(current.left, value)
            else:
                current.left = Node(value)
        else:
            if current.right:
                self._insert_recursive(current.right, value)
            else:
                current.right = Node(value)

    def inorder(self):
        """
        Returns a list of values from in-order traversal.
        """
        result = []

        def traverse(node):
            if node:
                traverse(node.left)
                result.append(node.value)
                traverse(node.right)

        traverse(self.root)
        return result

    def preorder(self):
        """
        Returns a list of values from pre-order traversal.
        """
        result = []

        def traverse(node):
            if node:
                result.append(node.value)
                traverse(node.left)
                traverse(node.right)

        traverse(self.root)
        return result

    def postorder(self):
        """
        Returns a list of values from post-order traversal.
        """
        result = []

        def traverse(node):
            if node:
                traverse(node.left)
                traverse(node.right)
                result.append(node.value)

        traverse(self.root)
        return result


if __name__ == "__main__":
    # Demo
    tree = BinaryTree()
    for val in [7, 3, 9, 1, 5, 8, 10]:
        tree.insert(val)

    print("In-order Traversal:  ", tree.inorder())
    print("Pre-order Traversal: ", tree.preorder())
    print("Post-order Traversal:", tree.postorder())
