"""
delete_directory.py

Deletes a directory and all of its contents recursively.
Use with caution: this action is permanent.
"""

import shutil
import os
from pathlib import Path


def delete_directory(path: str) -> None:
    """
    Deletes the specified directory and its contents.

    Args:
        path (str): Path to the directory to delete.
    """
    abs_path = Path(path).resolve()

    if not abs_path.exists():
        print(f"Directory does not exist: {abs_path}")
        return

    if not abs_path.is_dir():
        print(f"Path is not a directory: {abs_path}")
        return

    try:
        shutil.rmtree(abs_path)
        print(f"Deleted directory: {abs_path}")
    except Exception as e:
        print(f"Failed to delete directory: {e}")


if __name__ == "__main__":
    # Example usage
    target_dir = "example_folder/subfolder"
    delete_directory(target_dir)
