"""
trie_example.py

Implements a basic Trie (prefix tree) data structure that supports:
- insert(word): Insert a word into the trie.
- search(word): Return True if the word exists in the trie.
- starts_with(prefix): Return True if any word in the trie starts with the given prefix.
"""

class TrieNode:
    """
    Represents a single node in the Trie.
    Each node contains a dictionary of children and a flag to mark the end of a word.
    """
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    """
    The Trie data structure for storing strings efficiently by common prefixes.
    """
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """
        Inserts a word into the Trie.

        Args:
            word (str): The word to insert.
        """
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word: str) -> bool:
        """
        Returns True if the word exists in the Trie.

        Args:
            word (str): The word to search.

        Returns:
            bool: True if the word exists, False otherwise.
        """
        node = self._find_node(word)
        return node.is_end_of_word if node else False

    def starts_with(self, prefix: str) -> bool:
        """
        Returns True if any word in the Trie starts with the given prefix.

        Args:
            prefix (str): The prefix to search for.

        Returns:
            bool: True if any word starts with the prefix, False otherwise.
        """
        return self._find_node(prefix) is not None

    def _find_node(self, prefix: str):
        """
        Helper function to traverse the Trie up to the end of a prefix.

        Args:
            prefix (str): The prefix or word to search.

        Returns:
            TrieNode: The node where the prefix ends, or None if not found.
        """
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node


if __name__ == "__main__":
    # Demo usage
    trie = Trie()
    words = ["apple", "app", "bat", "ball", "banana"]
    for word in words:
        trie.insert(word)

    print("Search 'apple':", trie.search("apple"))       # True
    print("Search 'app':", trie.search("app"))           # True
    print("Search 'appl':", trie.search("appl"))         # False
    print("Starts with 'ba':", trie.starts_with("ba"))   # True
    print("Starts with 'ban':", trie.starts_with("ban")) # True
    print("Starts with 'cat':", trie.starts_with("cat")) # False
