"""
add_days_to_date.py

Demonstrates how to add a specific number of days to a date using Python's `datetime` module.
"""

from datetime import datetime, timedelta


def add_days(date_str: str, days: int, fmt: str = "%Y-%m-%d") -> str:
    """
    Adds a number of days to a given date string.

    Args:
        date_str (str): Input date in string format.
        days (int): Number of days to add (can be negative).
        fmt (str): Format of the input/output date string.

    Returns:
        str: New date string after adding days.
    """
    original_date = datetime.strptime(date_str, fmt)
    new_date = original_date + timedelta(days=days)
    return new_date.strftime(fmt)


if __name__ == "__main__":
    # Example usage
    input_date = "2025-07-08"
    days_to_add = 10

    result = add_days(input_date, days_to_add)
    print(f"Original date: {input_date}")
    print(f"After adding {days_to_add} days: {result}")

    # Example with negative days
    print("7 days ago:", add_days(input_date, -7))
