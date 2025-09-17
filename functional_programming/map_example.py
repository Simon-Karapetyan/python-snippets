"""
map_example.py

Demonstrates how to use Python's built-in `map()` function to apply transformations to sequences.
`map()` is a functional programming tool that applies a function to every item in an iterable.
"""


def square(n: int) -> int:
    """Returns the square of a number."""
    return n * n


if __name__ == "__main__":
    numbers = list(range(1, 6))

    # Using a named function
    squared = list(map(square, numbers))
    print("Squared numbers (named function):", squared)

    # Using a lambda function
    doubled = list(map(lambda x: x * 2, numbers))
    print("Doubled numbers (lambda):", doubled)

    # Mapping with multiple iterables
    nums1 = [1, 2, 3]
    nums2 = [10, 20, 30]
    summed = list(map(lambda a, b: a + b, nums1, nums2))
    print("Element-wise sum:", summed)
