"""
generator_expression.py

Demonstrates the use of generator expressions in Python for memory-efficient, lazy iteration.
Generator expressions are similar to list comprehensions but use parentheses () instead of brackets [].
"""

def square_generator(n: int):
    """
    Creates a generator that yields squares of numbers from 0 to n-1.

    Args:
        n (int): Upper limit (exclusive).

    Returns:
        generator: Generator of squared numbers.
    """
    return (x * x for x in range(n))


if __name__ == "__main__":
    gen = square_generator(10)

    print("Squares from 0 to 9:")
    for value in gen:
        print(value)

    # Demonstrating lazy evaluation
    big_gen = (x * x for x in range(1_000_000))
    print("\nFirst 5 squares from a large generator:")
    for i, val in enumerate(big_gen):
        if i >= 5:
            break
        print(val)
