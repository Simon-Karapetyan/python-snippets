"""
time_diff.py

Calculates the time difference between two datetime strings and returns the result
in days, hours, minutes, and seconds.
"""

from datetime import datetime


def time_difference(start: str, end: str, fmt: str = "%Y-%m-%d %H:%M:%S") -> dict:
    """
    Calculates the time difference between two datetime strings.

    Args:
        start (str): Start datetime string.
        end (str): End datetime string.
        fmt (str): Format of the input datetime strings.

    Returns:
        dict: Dictionary with 'days', 'hours', 'minutes', 'seconds'.
    """
    start_dt = datetime.strptime(start, fmt)
    end_dt = datetime.strptime(end, fmt)
    delta = abs(end_dt - start_dt)

    total_seconds = int(delta.total_seconds())
    days = total_seconds // 86400
    hours = (total_seconds % 86400) // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60

    return {
        "days": days,
        "hours": hours,
        "minutes": minutes,
        "seconds": seconds
    }


if __name__ == "__main__":
    start_time = "2025-07-08 12:00:00"
    end_time = "2025-07-10 15:45:30"

    diff = time_difference(start_time, end_time)
    print(f"Time difference between {start_time} and {end_time}:")
    print(f"{diff['days']}d {diff['hours']}h {diff['minutes']}m {diff['seconds']}s")
