"""
start_of_week.py

Finds the start of the week (Monday by default) for a given date.
This is useful for grouping data by weeks or aligning events to weekly intervals.
"""

from datetime import datetime, timedelta


def get_start_of_week(date: datetime, week_start: int = 0) -> datetime:
    """
    Returns the start of the week for the given date.

    Args:
        date (datetime): The reference date.
        week_start (int): Day the week starts on (0=Monday, 6=Sunday).

    Returns:
        datetime: The datetime representing the start of the week.
    """
    days_to_subtract = (date.weekday() - week_start) % 7
    return date - timedelta(days=days_to_subtract)


if __name__ == "__main__":
    today = datetime.today()
    monday = get_start_of_week(today)  # Default is Monday

    print("Today:", today.strftime("%Y-%m-%d"))
    print("Start of this week (Monday):", monday.strftime("%Y-%m-%d"))

    sunday = get_start_of_week(today, week_start=6)
    print("Start of this week (Sunday):", sunday.strftime("%Y-%m-%d"))
