"""
process_pool_example.py

Demonstrates the use of concurrent.futures.ProcessPoolExecutor to execute
CPU-bound operations concurrently. In this case, we compute factorials
of large numbers in parallel.
"""

import concurrent.futures
import math
import time


def compute_factorial(n: int) -> int:
    """
    Computes the factorial of a given number.

    Args:
        n (int): Number to compute factorial for.

    Returns:
        int: Factorial of n.
    """
    return math.factorial(n)


def main():
    """
    Runs multiple factorial computations in parallel using ProcessPoolExecutor.
    This is ideal for CPU-bound tasks.
    """
    numbers = [50000, 60000, 70000, 80000]  # CPU-heavy inputs

    start = time.time()

    with concurrent.futures.ProcessPoolExecutor() as executor:
        results = list(executor.map(compute_factorial, numbers))

    end = time.time()

    for i, result in enumerate(results):
        print(f"{numbers[i]}! computed. Number of digits: {len(str(result))}")

    print(f"\nTotal time: {round(end - start, 2)} seconds")


if __name__ == "__main__":
    main()
