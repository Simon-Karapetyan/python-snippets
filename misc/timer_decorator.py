"""
timer_decorator.py

Provides a decorator that times how long a function takes to execute.
Useful for performance monitoring and benchmarking.
"""

import time
from functools import wraps


def timer(func):
    """
    Decorator that prints the execution time of the decorated function.

    Args:
        func (Callable): Function to wrap.

    Returns:
        Callable: Wrapped function with timing.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        duration = end - start
        print(f"[TIMER] Function '{func.__name__}' executed in {duration:.4f} seconds.")
        return result

    return wrapper


@timer
def slow_function():
    """Example function that simulates a slow task."""
    time.sleep(1.5)
    return "Done sleeping!"


if __name__ == "__main__":
    output = slow_function()
    print("Result:", output)
