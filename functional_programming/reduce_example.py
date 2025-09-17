"""
reduce_example.py

Demonstrates the use of `functools.reduce()` to accumulate or reduce a sequence into a single value.
Typical use cases include summing, multiplying, or combining elements.
"""

from functools import reduce
from typing import List


def multiply(x: int, y: int) -> int:
    """Returns the product of x and y."""
    return x * y


if __name__ == "__main__":
    numbers: List[int] = [1, 2, 3, 4, 5]

    # Using a named function
    product = reduce(multiply, numbers)
    print("Product (named function):", product)

    # Using a lambda
    summation = reduce(lambda x, y: x + y, numbers)
    print("Sum (lambda):", summation)

    # Using an initial value
    total_with_start = reduce(lambda x, y: x + y, numbers, 10)
    print("Sum with initial value (10):", total_with_start)
