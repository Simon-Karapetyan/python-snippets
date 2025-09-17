"""
sum_of_digits.py

Calculates the sum of the digits of a non-negative integer.
Example: 123 → 1 + 2 + 3 = 6
"""


def sum_of_digits(n: int) -> int:
    """
    Returns the sum of the digits of a number.

    Args:
        n (int): A non-negative integer.

    Returns:
        int: Sum of the digits.
    """
    if n < 0:
        raise ValueError("Only non-negative integers are allowed.")

    return sum(int(digit) for digit in str(n))


if __name__ == "__main__":
    test_numbers = [0, 5, 42, 123, 9999, 10001]

    for num in test_numbers:
        result = sum_of_digits(num)
        print(f"Sum of digits of {num} = {result}")
