"""
longest_common_prefix.py

Finds the longest common prefix string amongst an array of strings.
If there is no common prefix, returns an empty string.
"""

from typing import List


def longest_common_prefix(words: List[str]) -> str:
    """
    Finds the longest common prefix among a list of words.

    Args:
        words (List[str]): List of input strings.

    Returns:
        str: The longest common prefix.
    """
    if not words:
        return ""

    # Start with the first word as the prefix
    prefix = words[0]

    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""

    return prefix


if __name__ == "__main__":
    word_list = ["flower", "flow", "flight"]
    result = longest_common_prefix(word_list)
    print(f"Words: {word_list}")
    print(f"Longest common prefix: '{result}'")
