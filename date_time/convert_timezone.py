"""
convert_timezone.py

Demonstrates how to convert a datetime from one timezone to another using `pytz`.

Requirements:
- Install pytz: pip install pytz
"""

from datetime import datetime
import pytz


def convert_timezone(dt_str: str, from_tz_str: str, to_tz_str: str, fmt: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Converts a datetime string from one timezone to another.

    Args:
        dt_str (str): Input datetime string (e.g., "2025-07-08 12:00:00").
        from_tz_str (str): Source timezone (e.g., "UTC", "Europe/London").
        to_tz_str (str): Target timezone (e.g., "Asia/Yerevan").
        fmt (str): Format of the input/output datetime string.

    Returns:
        str: The converted datetime string in the target timezone.
    """
    # Parse the naive datetime
    naive_dt = datetime.strptime(dt_str, fmt)

    # Define timezones
    from_tz = pytz.timezone(from_tz_str)
    to_tz = pytz.timezone(to_tz_str)

    # Localize and convert
    localized_dt = from_tz.localize(naive_dt)
    converted_dt = localized_dt.astimezone(to_tz)

    return converted_dt.strftime(fmt)


if __name__ == "__main__":
    dt = "2025-07-08 14:00:00"
    from_timezone = "UTC"
    to_timezone = "Asia/Yerevan"

    converted = convert_timezone(dt, from_timezone, to_timezone)
    print(f"Original ({from_timezone}): {dt}")
    print(f"Converted ({to_timezone}): {converted}")
