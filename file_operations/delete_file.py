"""
delete_file.py

Demonstrates how to delete a file using:
1. os.remove()
2. pathlib.Path.unlink()
Includes error handling for missing files.
"""

import os
from pathlib import Path


def delete_with_os(path: str) -> None:
    """
    Deletes a file using os.remove.

    Args:
        path (str): Path to the file.
    """
    if os.path.isfile(path):
        os.remove(path)
        print(f"Deleted (os): {path}")
    else:
        print(f"File not found: {path}")


def delete_with_pathlib(path: str) -> None:
    """
    Deletes a file using pathlib.Path.unlink.

    Args:
        path (str): Path to the file.
    """
    p = Path(path)
    if p.is_file():
        p.unlink()
        print(f"Deleted (pathlib): {path}")
    else:
        print(f"File not found: {path}")


if __name__ == "__main__":
    file_path = "sample.txt"

    # Choose one method:
    delete_with_os(file_path)
    # delete_with_pathlib(file_path)
