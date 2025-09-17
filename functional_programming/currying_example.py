"""
currying_example.py

Demonstrates currying: transforming a multi-argument function into a sequence of single-argument functions.
Currying is a core concept in functional programming that increases modularity and reusability.
"""


def multiply(a: int):
    """
    Curried multiply function.

    Args:
        a (int): First number.

    Returns:
        function: A function that takes the second number and returns the product.
    """
    def inner(b: int):
        return a * b
    return inner


if __name__ == "__main__":
    double = multiply(2)     # returns a function that multiplies by 2
    triple = multiply(3)     # returns a function that multiplies by 3

    print("Double of 5:", double(5))   # 10
    print("Triple of 5:", triple(5))   # 15
    print("4 * 6:", multiply(4)(6))    # 24 (curried call in one line)
