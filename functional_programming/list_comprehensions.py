"""
list_comprehensions.py

Demonstrates the use of list comprehensions in Python for transforming and filtering data.
List comprehensions are concise alternatives to traditional for-loops.
"""

if __name__ == "__main__":
    numbers = list(range(1, 11))

    # Square each number
    squares = [x ** 2 for x in numbers]
    print("Squares:", squares)

    # Filter even numbers
    evens = [x for x in numbers if x % 2 == 0]
    print("Even numbers:", evens)

    # Create pairs (x, y) where x < y
    pairs = [(x, y) for x in range(3) for y in range(3) if x < y]
    print("Pairs (x < y):", pairs)

    # Convert strings to uppercase
    words = ["hello", "world", "python"]
    upper_words = [word.upper() for word in words]
    print("Uppercase words:", upper_words)

    # Flatten a nested list
    nested = [[1, 2], [3, 4], [5, 6]]
    flat = [item for sublist in nested for item in sublist]
    print("Flattened list:", flat)
