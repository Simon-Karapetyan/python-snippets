"""
get_current_time.py

Shows how to get the current date and time in local timezone and UTC using `datetime.now()`
and `datetime.utcnow()`.
"""

from datetime import datetime


def get_current_time(fmt: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Returns the current local time as a formatted string.

    Args:
        fmt (str): Format string for output.

    Returns:
        str: Current time in the given format.
    """
    return datetime.now().strftime(fmt)


def get_current_utc_time(fmt: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Returns the current UTC time as a formatted string.

    Args:
        fmt (str): Format string for output.

    Returns:
        str: Current UTC time in the given format.
    """
    return datetime.utcnow().strftime(fmt)


if __name__ == "__main__":
    print("Local Time:", get_current_time())
    print("UTC Time  :", get_current_utc_time())
