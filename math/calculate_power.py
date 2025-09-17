"""
calculate_power.py

Demonstrates different ways to calculate powers in Python:
- Manual loop-based exponentiation
- Using the ** operator
- Using the built-in pow() function
"""


def power_manual(base: float, exponent: int) -> float:
    """
    Calculates base raised to the power of exponent manually using a loop.

    Args:
        base (float): The base number.
        exponent (int): The exponent (can be 0 or positive).

    Returns:
        float: Result of base ** exponent.
    """
    if exponent < 0:
        raise ValueError("Manual method does not support negative exponents.")
    result = 1
    for _ in range(exponent):
        result *= base
    return result


def power_builtin_operator(base: float, exponent: float) -> float:
    """Uses the ** operator to calculate power."""
    return base ** exponent


def power_builtin_function(base: float, exponent: float) -> float:
    """Uses the built-in pow() function."""
    return pow(base, exponent)


if __name__ == "__main__":
    base = 2
    exponent = 5

    print(f"{base}^{exponent} (manual):", power_manual(base, exponent))
    print(f"{base}^{exponent} (** operator):", power_builtin_operator(base, exponent))
    print(f"{base}^{exponent} (pow function):", power_builtin_function(base, exponent))
