"""
count_vowels_consonants.py

Counts the number of vowels and consonants in a string.
Non-alphabetic characters are ignored.
"""

def count_vowels_and_consonants(text: str) -> tuple[int, int]:
    """
    Counts vowels and consonants in the input text.

    Args:
        text (str): Input string.

    Returns:
        tuple[int, int]: (vowel_count, consonant_count)
    """
    vowels = set("aeiou")
    vowel_count = 0
    consonant_count = 0

    for char in text.lower():
        if char.isalpha():
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    return vowel_count, consonant_count


if __name__ == "__main__":
    samples = [
        "Hello, World!",
        "Python Programming",
        "12345",
        "OpenAI GPT",
    ]

    for text in samples:
        vowels, consonants = count_vowels_and_consonants(text)
        print(f"Text: {text!r}")
        print(f"  Vowels: {vowels}")
        print(f"  Consonants: {consonants}\n")
