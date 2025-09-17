"""
find_substring.py

Finds the position(s) of a substring within a larger string.
Supports first match and all matches.
"""


def find_first_occurrence(text: str, substring: str) -> int:
    """
    Returns the index of the first occurrence of the substring in text.

    Args:
        text (str): The full text.
        substring (str): The substring to search for.

    Returns:
        int: Index of the first match, or -1 if not found.
    """
    return text.find(substring)


def find_all_occurrences(text: str, substring: str) -> list[int]:
    """
    Finds all start indices where the substring occurs in the text.

    Args:
        text (str): The full text.
        substring (str): The substring to search for.

    Returns:
        list[int]: List of all matching start indices.
    """
    indices = []
    index = text.find(substring)
    while index != -1:
        indices.append(index)
        index = text.find(substring, index + 1)
    return indices


if __name__ == "__main__":
    sample_text = "This is a test. This test is simple. Test it well."
    query = "test"

    first = find_first_occurrence(sample_text.lower(), query)
    all_matches = find_all_occurrences(sample_text.lower(), query)

    print(f"Text: {sample_text}")
    print(f"Searching for: '{query}'")
    print(f"First occurrence at index: {first}")
    print(f"All occurrences at indices: {all_matches}")
