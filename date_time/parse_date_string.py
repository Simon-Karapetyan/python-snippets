"""
parse_date_string.py

Demonstrates how to parse date strings into `datetime` objects using Python's `datetime.strptime`.

This is useful when reading dates from user input, files, APIs, etc.
"""

from datetime import datetime


def parse_date(date_str: str, fmt: str = "%Y-%m-%d") -> datetime:
    """
    Parses a date string into a datetime object.

    Args:
        date_str (str): The date string to parse (e.g., "2025-07-08").
        fmt (str): The expected format of the input string.

    Returns:
        datetime: Parsed datetime object.
    """
    return datetime.strptime(date_str, fmt)


if __name__ == "__main__":
    dates = [
        ("2025-07-08", "%Y-%m-%d"),
        ("08/07/2025", "%d/%m/%Y"),
        ("July 8, 2025", "%B %d, %Y"),
        ("2025-07-08 14:30", "%Y-%m-%d %H:%M")
    ]

    for date_str, fmt in dates:
        parsed = parse_date(date_str, fmt)
        print(f"Original: {date_str} | Parsed: {parsed} | Type: {type(parsed)}")
