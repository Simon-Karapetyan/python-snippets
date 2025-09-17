"""
check_file_exists.py

Demonstrates two ways to check if a file exists:
1. Using `os.path.exists`
2. Using `pathlib.Path.exists`
"""

import os
from pathlib import Path


def check_with_os(path: str) -> bool:
    """
    Checks if the file exists using os.path.

    Args:
        path (str): Path to the file.

    Returns:
        bool: True if file exists, False otherwise.
    """
    return os.path.exists(path)


def check_with_pathlib(path: str) -> bool:
    """
    Checks if the file exists using pathlib.

    Args:
        path (str): Path to the file.

    Returns:
        bool: True if file exists, False otherwise.
    """
    return Path(path).exists()


if __name__ == "__main__":
    file_path = "sample.txt"

    print(f"Using os.path: File exists? {check_with_os(file_path)}")
    print(f"Using pathlib : File exists? {check_with_pathlib(file_path)}")
