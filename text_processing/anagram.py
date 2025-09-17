"""
anagram.py

Checks if two strings are anagrams of each other.
Anagrams contain the same characters, just rearranged.
"""

def are_anagrams(str1: str, str2: str) -> bool:
    """
    Determines if two strings are anagrams (case-insensitive, ignoring spaces).

    Args:
        str1 (str): First string.
        str2 (str): Second string.

    Returns:
        bool: True if the strings are anagrams, False otherwise.
    """
    clean1 = sorted(str1.replace(" ", "").lower())
    clean2 = sorted(str2.replace(" ", "").lower())
    return clean1 == clean2


if __name__ == "__main__":
    pairs = [
        ("listen", "silent"),
        ("triangle", "integral"),
        ("apple", "pale"),
        ("A gentleman", "Elegant man"),
    ]

    for first, second in pairs:
        result = are_anagrams(first, second)
        status = "✅ Anagram" if result else "❌ Not anagram"
        print(f"{first!r} vs {second!r}: {status}")
