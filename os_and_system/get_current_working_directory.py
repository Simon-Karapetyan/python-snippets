"""
get_current_working_directory.py

Prints the current working directory using both os and pathlib modules.
"""

import os
from pathlib import Path


def get_cwd_os() -> str:
    """Returns the current working directory using os module."""
    return os.getcwd()


def get_cwd_pathlib() -> str:
    """Returns the current working directory using pathlib module."""
    return str(Path.cwd())


if __name__ == "__main__":
    print("Current Working Directory (os):", get_cwd_os())
    print("Current Working Directory (pathlib):", get_cwd_pathlib())
