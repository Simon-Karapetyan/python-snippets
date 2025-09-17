"""
fibonacci_sequence.py

Generates the Fibonacci sequence using:
1. Iterative method
2. Recursive method
3. Generator function
"""

from typing import Generator


def fibonacci_iterative(n: int) -> list[int]:
    """
    Generates the first n Fibonacci numbers iteratively.

    Args:
        n (int): Number of Fibonacci numbers to generate.

    Returns:
        list[int]: List of Fibonacci numbers.
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]

    sequence = [0, 1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


def fibonacci_recursive(n: int) -> int:
    """
    Returns the nth Fibonacci number using recursion.

    Args:
        n (int): Index of the Fibonacci number.

    Returns:
        int: nth Fibonacci number.
    """
    if n < 0:
        raise ValueError("Index cannot be negative.")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_generator(limit: int) -> Generator[int, None, None]:
    """
    Generator that yields Fibonacci numbers up to a given count.

    Args:
        limit (int): Number of Fibonacci numbers to yield.

    Yields:
        int: The next Fibonacci number.
    """
    a, b = 0, 1
    for _ in range(limit):
        yield a
        a, b = b, a + b


if __name__ == "__main__":
    count = 10

    print("Fibonacci sequence (iterative):", fibonacci_iterative(count))

    print("\nFibonacci numbers (generator):")
    for num in fibonacci_generator(count):
        print(num, end=" ")

    print("\n\nFibonacci numbers (recursive):")
    for i in range(count):
        print(f"F({i}) = {fibonacci_recursive(i)}")
