"""
palindrome_check.py

Checks if a given string is a palindrome.
Ignores case, spaces, and punctuation.
"""

import re


def is_palindrome(text: str) -> bool:
    """
    Checks if the given text is a palindrome.

    Args:
        text (str): The input string.

    Returns:
        bool: True if palindrome, False otherwise.
    """
    cleaned = re.sub(r'[^a-zA-Z0-9]', '', text.lower())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    samples = [
        "A man, a plan, a canal: Panama",
        "racecar",
        "Hello, World!",
        "No lemon, no melon"
    ]

    for s in samples:
        result = is_palindrome(s)
        print(f"'{s}' → Palindrome? {result}")
