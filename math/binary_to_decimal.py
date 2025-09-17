"""
binary_to_decimal.py

Converts a binary string (e.g., "1011") to its decimal integer equivalent.
Demonstrates both manual conversion and built-in functionality.
"""


def binary_to_decimal_manual(binary_str: str) -> int:
    """
    Converts a binary string to a decimal number manually.

    Args:
        binary_str (str): A string representing a binary number (e.g., "1011").

    Returns:
        int: Decimal equivalent of the binary string.
    """
    decimal = 0
    for index, digit in enumerate(reversed(binary_str)):
        if digit not in ("0", "1"):
            raise ValueError(f"Invalid binary digit: '{digit}'")
        decimal += int(digit) * (2 ** index)
    return decimal


def binary_to_decimal_builtin(binary_str: str) -> int:
    """
    Converts a binary string to a decimal number using Python's built-in function.

    Args:
        binary_str (str): A string representing a binary number.

    Returns:
        int: Decimal equivalent.
    """
    return int(binary_str, 2)


if __name__ == "__main__":
    binary_input = "1101"

    print("Binary input:", binary_input)
    print("Decimal (manual):", binary_to_decimal_manual(binary_input))
    print("Decimal (builtin):", binary_to_decimal_builtin(binary_input))
