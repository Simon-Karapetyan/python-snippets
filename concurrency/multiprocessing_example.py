"""
multiprocessing_example.py

Demonstrates the use of Python's multiprocessing module to parallelize CPU-bound tasks.
In this example, we calculate the square of numbers using multiple processes.
"""

from multiprocessing import Pool, cpu_count
import time


def square(n: int) -> int:
    """
    Computes the square of a given number.

    Args:
        n (int): The number to square.

    Returns:
        int: The square of n.
    """
    return n * n


def main():
    """
    Uses a Pool of processes to compute squares in parallel.
    """
    numbers = list(range(1, 11))
    print(f"Input numbers: {numbers}")
    print(f"Using {cpu_count()} CPU cores")

    start_time = time.time()

    with Pool() as pool:
        results = pool.map(square, numbers)

    end_time = time.time()

    print(f"Squares: {results}")
    print(f"Time taken: {round(end_time - start_time, 2)} seconds")


if __name__ == "__main__":
    main()
