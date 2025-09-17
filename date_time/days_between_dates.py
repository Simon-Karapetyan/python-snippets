"""
days_between_dates.py

Calculates the number of days between two dates using Python's `datetime` module.
"""

from datetime import datetime


def days_between(date1: str, date2: str, fmt: str = "%Y-%m-%d") -> int:
    """
    Returns the absolute number of days between two date strings.

    Args:
        date1 (str): The first date string (e.g., "2025-07-01").
        date2 (str): The second date string (e.g., "2025-07-08").
        fmt (str): The format of the input date strings.

    Returns:
        int: Number of days between the two dates.
    """
    d1 = datetime.strptime(date1, fmt)
    d2 = datetime.strptime(date2, fmt)
    delta = abs((d2 - d1).days)
    return delta


if __name__ == "__main__":
    d1 = "2025-07-01"
    d2 = "2025-07-08"

    print(f"Days between {d1} and {d2}: {days_between(d1, d2)} days")
