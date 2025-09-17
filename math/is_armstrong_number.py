"""
is_armstrong_number.py

Checks whether a given number is an Armstrong number.
An Armstrong number is equal to the sum of its digits each raised to the power of the number of digits.
Example: 153 = 1³ + 5³ + 3³ = 153
"""


def is_armstrong_number(n: int) -> bool:
    """
    Determines if a number is an Armstrong number.

    Args:
        n (int): The number to check.

    Returns:
        bool: True if n is an Armstrong number, False otherwise.
    """
    digits = str(n)
    num_digits = len(digits)
    total = sum(int(d) ** num_digits for d in digits)
    return n == total


if __name__ == "__main__":
    test_numbers = [0, 1, 153, 370, 371, 407, 9474, 9475]

    for num in test_numbers:
        result = is_armstrong_number(num)
        print(f"{num} is an Armstrong number? {result}")
