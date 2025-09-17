"""
word_count.py

Counts the total number of words and the frequency of each word in a text.
"""

import re
from collections import Counter


def word_count(text: str) -> dict[str, int]:
    """
    Counts the frequency of each word in the input text.

    Args:
        text (str): Input string.

    Returns:
        dict[str, int]: Dictionary of word frequencies.
    """
    # Normalize and extract words (alphanumeric only)
    words = re.findall(r'\b\w+\b', text.lower())
    return dict(Counter(words))


if __name__ == "__main__":
    sample_text = "Hello world! Hello, Python. This is a test. Python is great."
    word_freq = word_count(sample_text)

    print(f"Total words: {sum(word_freq.values())}")
    for word, count in word_freq.items():
        print(f"{word}: {count}")
