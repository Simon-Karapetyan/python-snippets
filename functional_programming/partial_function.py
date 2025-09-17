"""
partial_function.py

Demonstrates how to use functools.partial to create partially applied functions.
This is useful when you want to fix some arguments of a function and reuse it with fewer parameters.
"""

from functools import partial


def power(base: int, exponent: int) -> int:
    """
    Returns base raised to the power of exponent.

    Args:
        base (int): The base number.
        exponent (int): The exponent to raise the base to.

    Returns:
        int: Result of base ** exponent.
    """
    return base ** exponent


if __name__ == "__main__":
    # Create a function that always raises to the power of 2
    square = partial(power, exponent=2)
    cube = partial(power, exponent=3)

    print("square(4):", square(4))   # 16
    print("cube(4):", cube(4))       # 64

    # Fixing the base instead
    two_to_power = partial(power, 2)
    print("2^5:", two_to_power(5))   # 32
