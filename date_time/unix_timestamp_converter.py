"""
unix_timestamp_converter.py

Converts between Unix timestamps and human-readable datetime strings using Python's `datetime` module.

- Unix timestamp = number of seconds since Jan 1, 1970 (UTC)
"""

from datetime import datetime


def timestamp_to_datetime(ts: int, fmt: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Converts a Unix timestamp (int) to a formatted datetime string.

    Args:
        ts (int): Unix timestamp (e.g., 1720455600).
        fmt (str): Desired output format.

    Returns:
        str: Datetime string in the given format.
    """
    return datetime.utcfromtimestamp(ts).strftime(fmt)


def datetime_to_timestamp(dt_str: str, fmt: str = "%Y-%m-%d %H:%M:%S") -> int:
    """
    Converts a datetime string to a Unix timestamp (UTC-based).

    Args:
        dt_str (str): Datetime string (e.g., "2025-07-08 12:00:00").
        fmt (str): Format of the input datetime string.

    Returns:
        int: Unix timestamp.
    """
    dt = datetime.strptime(dt_str, fmt)
    return int(dt.timestamp())


if __name__ == "__main__":
    # Convert timestamp to datetime
    ts = 1751976000
    print("Unix timestamp:", ts)
    print("Datetime (UTC):", timestamp_to_datetime(ts))

    # Convert datetime to timestamp
    dt_str = "2025-07-08 12:00:00"
    print("\nDatetime:", dt_str)
    print("Unix timestamp:", datetime_to_timestamp(dt_str))
