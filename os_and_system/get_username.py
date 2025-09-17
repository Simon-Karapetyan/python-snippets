"""
get_username.py

Retrieves the current system username using multiple methods.
"""

import os
import getpass


def get_username_os() -> str:
    """Gets the current username using os.getlogin()."""
    try:
        return os.getlogin()
    except OSError:
        return "Unavailable via os.getlogin() on this platform"


def get_username_getpass() -> str:
    """Gets the current username using getpass.getuser()."""
    return getpass.getuser()


if __name__ == "__main__":
    print("Username (os.getlogin):", get_username_os())
    print("Username (getpass.getuser):", get_username_getpass())
