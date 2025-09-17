"""
is_leap_year.py

Checks whether a given year is a leap year using Python's `calendar` module.
A leap year is divisible by 4, but not by 100 unless it is also divisible by 400.
"""

import calendar


def is_leap_year(year: int) -> bool:
    """
    Returns True if the given year is a leap year, else False.

    Args:
        year (int): The year to check.

    Returns:
        bool: True if leap year, False otherwise.
    """
    return calendar.isleap(year)


if __name__ == "__main__":
    test_years = [2020, 2021, 1900, 2000, 2024]

    for y in test_years:
        result = "Leap Year" if is_leap_year(y) else "Not a Leap Year"
        print(f"{y}: {result}")
