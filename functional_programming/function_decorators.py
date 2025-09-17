"""
function_decorators.py

Demonstrates how to define and apply a simple function decorator in Python.
Decorators allow behavior to be added to functions in a clean, reusable way.
"""


def logger(func):
    """
    A simple decorator that logs function calls.

    Args:
        func (callable): The function to wrap.

    Returns:
        callable: Wrapped function with logging.
    """
    def wrapper(*args, **kwargs):
        print(f"[LOG] Calling: {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOG] Returned: {result}")
        return result
    return wrapper


@logger
def add(a: int, b: int) -> int:
    """Returns the sum of a and b."""
    return a + b


@logger
def greet(name: str) -> str:
    """Returns a greeting message."""
    return f"Hello, {name}!"


if __name__ == "__main__":
    add(3, 4)
    greet("Alice")
