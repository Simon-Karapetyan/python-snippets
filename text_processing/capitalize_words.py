"""
capitalize_words.py

Capitalizes the first letter of each word in a string.
Useful for formatting names, titles, or sentences.
"""


def capitalize_words(text: str) -> str:
    """
    Capitalizes the first letter of each word.

    Args:
        text (str): Input string.

    Returns:
        str: String with each word capitalized.
    """
    return text.title()


if __name__ == "__main__":
    examples = [
        "hello world",
        "this is a test",
        "python programming language",
        "john DOE",
    ]

    for sentence in examples:
        result = capitalize_words(sentence)
        print(f"Original : {sentence}")
        print(f"Capitalized: {result}\n")
