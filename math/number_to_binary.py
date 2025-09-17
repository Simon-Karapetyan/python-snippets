"""
number_to_binary.py

Converts a decimal number to its binary string representation.
Demonstrates both manual conversion and use of Python's built-in `bin()` function.
"""


def number_to_binary_manual(n: int) -> str:
    """
    Manually converts a non-negative integer to binary.

    Args:
        n (int): A non-negative integer.

    Returns:
        str: Binary representation without '0b' prefix.
    """
    if n == 0:
        return "0"

    binary = ""
    while n > 0:
        binary = str(n % 2) + binary
        n = n // 2
    return binary


def number_to_binary_builtin(n: int) -> str:
    """
    Converts a number to binary using Python's built-in bin().

    Args:
        n (int): A non-negative integer.

    Returns:
        str: Binary string without '0b' prefix.
    """
    return bin(n)[2:]


if __name__ == "__main__":
    numbers = [0, 1, 5, 10, 42, 255]

    for num in numbers:
        manual = number_to_binary_manual(num)
        builtin = number_to_binary_builtin(num)
        print(f"{num} -> binary (manual): {manual}, binary (builtin): {builtin}")
