"""
lambda_functions.py

Demonstrates the use of lambda (anonymous) functions in Python.
Lambda functions are useful for short operations passed to higher-order functions like map, filter, and sorted.
"""


if __name__ == "__main__":
    # Simple lambda to add two numbers
    add = lambda a, b: a + b
    print("add(2, 3) =", add(2, 3))

    # Sorting a list of tuples by the second item
    pairs = [(1, 'b'), (2, 'a'), (3, 'c')]
    sorted_pairs = sorted(pairs, key=lambda x: x[1])
    print("Sorted by second element:", sorted_pairs)

    # Filtering even numbers using lambda
    nums = list(range(10))
    evens = list(filter(lambda x: x % 2 == 0, nums))
    print("Even numbers:", evens)

    # Squaring numbers using map and lambda
    squares = list(map(lambda x: x ** 2, nums))
    print("Squares:", squares)
