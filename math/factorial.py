"""
factorial.py

Computes the factorial of a number using:
1. Iterative method
2. Recursive method
3. Built-in math.factorial()
"""

import math


def factorial_iterative(n: int) -> int:
    """
    Calculates factorial using a loop.

    Args:
        n (int): A non-negative integer.

    Returns:
        int: n!
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_recursive(n: int) -> int:
    """
    Calculates factorial recursively.

    Args:
        n (int): A non-negative integer.

    Returns:
        int: n!
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)


if __name__ == "__main__":
    num = 5

    print(f"Factorial of {num} (iterative):", factorial_iterative(num))
    print(f"Factorial of {num} (recursive):", factorial_recursive(num))
    print(f"Factorial of {num} (math module):", math.factorial(num))
