"""
format_date.py

Shows how to format dates into readable strings and parse strings back into datetime objects
using Python's built-in `datetime` module.
"""

from datetime import datetime


def format_date(date_str: str, from_format: str, to_format: str) -> str:
    """
    Converts a date string from one format to another.

    Args:
        date_str (str): Input date string (e.g., "2025-07-08").
        from_format (str): Format of the input date (e.g., "%Y-%m-%d").
        to_format (str): Desired output format (e.g., "%d %b, %Y").

    Returns:
        str: Reformatted date string.
    """
    dt = datetime.strptime(date_str, from_format)
    return dt.strftime(to_format)


if __name__ == "__main__":
    original = "2025-07-08"
    print("Original:", original)

    print("Formatted (DD/MM/YYYY):", format_date(original, "%Y-%m-%d", "%d/%m/%Y"))
    print("Formatted (Month Name):", format_date(original, "%Y-%m-%d", "%B %d, %Y"))
    print("Formatted (ISO 8601):", format_date(original, "%Y-%m-%d", "%Y-%m-%dT%H:%M:%S"))
