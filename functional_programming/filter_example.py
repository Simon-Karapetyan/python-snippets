"""
filter_example.py

Demonstrates the use of Python's built-in `filter()` function to extract values from a list
that satisfy a given condition.
"""


def is_even(n: int) -> bool:
    """
    Returns True if the number is even.

    Args:
        n (int): The number to check.

    Returns:
        bool: True if even, False otherwise.
    """
    return n % 2 == 0


if __name__ == "__main__":
    numbers = list(range(1, 21))

    # Using named function
    even_numbers = list(filter(is_even, numbers))
    print("Even numbers (named function):", even_numbers)

    # Using lambda
    odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
    print("Odd numbers (lambda):", odd_numbers)
