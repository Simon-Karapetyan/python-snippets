"""
recursion_example.py

Demonstrates basic recursion using the factorial function.
Recursion is a functional programming technique where a function solves a problem
by calling itself with a smaller input.
"""


def factorial(n: int) -> int:
    """
    Recursively calculates the factorial of n.

    Args:
        n (int): A non-negative integer.

    Returns:
        int: The factorial of n.

    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":
    for i in range(6):
        print(f"{i}! = {factorial(i)}")
