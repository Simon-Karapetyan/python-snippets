"""
remove_punctuation.py

Removes punctuation characters from a given text.
"""

import string


def remove_punctuation(text: str) -> str:
    """
    Removes all punctuation from the input text.

    Args:
        text (str): The input string.

    Returns:
        str: String without punctuation.
    """
    return text.translate(str.maketrans('', '', string.punctuation))


if __name__ == "__main__":
    sample = "Hello, world! This is a test... #python @2025"
    cleaned = remove_punctuation(sample)
    print(f"Original : {sample}")
    print(f"Cleaned  : {cleaned}")
