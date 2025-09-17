"""
is_perfect_number.py

Checks whether a number is a perfect number.

A perfect number is a number that is equal to the sum of its proper divisors.
Example: 28 → 1 + 2 + 4 + 7 + 14 = 28
"""


def is_perfect_number(n: int) -> bool:
    """
    Determines if a number is a perfect number.

    Args:
        n (int): The number to check.

    Returns:
        bool: True if n is a perfect number, False otherwise.
    """
    if n < 2:
        return False

    divisors = [1]
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n // i)
    return sum(divisors) == n


if __name__ == "__main__":
    test_numbers = [6, 28, 496, 8128, 33550336, 12, 97]

    for num in test_numbers:
        print(f"{num} is a perfect number? {is_perfect_number(num)}")
