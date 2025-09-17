"""
reverse_string.py

Reverses the input string.
"""

def reverse_string(text: str) -> str:
    """
    Returns the reversed version of the input string.

    Args:
        text (str): The string to reverse.

    Returns:
        str: Reversed string.
    """
    return text[::-1]


if __name__ == "__main__":
    sample = "Hello, world!"
    reversed_text = reverse_string(sample)
    print(f"Original : {sample}")
    print(f"Reversed : {reversed_text}")
