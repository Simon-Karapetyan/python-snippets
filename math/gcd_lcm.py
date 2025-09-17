"""
gcd_lcm.py

Calculates the GCD (Greatest Common Divisor) and LCM (Least Common Multiple) of two integers.
Includes both manual implementations and usage of Python's math module.
"""

import math


def gcd_manual(a: int, b: int) -> int:
    """
    Computes GCD using the Euclidean algorithm.

    Args:
        a (int): First number.
        b (int): Second number.

    Returns:
        int: Greatest common divisor of a and b.
    """
    while b:
        a, b = b, a % b
    return abs(a)


def lcm_manual(a: int, b: int) -> int:
    """
    Computes LCM using the relationship: LCM(a, b) = abs(a*b) // GCD(a, b)

    Args:
        a (int): First number.
        b (int): Second number.

    Returns:
        int: Least common multiple of a and b.
    """
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd_manual(a, b)


if __name__ == "__main__":
    x, y = 12, 18

    print(f"GCD of {x} and {y} (manual):", gcd_manual(x, y))
    print(f"GCD of {x} and {y} (math.gcd):", math.gcd(x, y))

    print(f"LCM of {x} and {y} (manual):", lcm_manual(x, y))
    print(f"LCM of {x} and {y} (math.lcm):", math.lcm(x, y))  # Python 3.9+
