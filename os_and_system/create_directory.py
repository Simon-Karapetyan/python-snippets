"""
create_directory.py

Creates a directory if it doesn't already exist.
Useful for setting up folder structures in scripts and projects.
"""

import os
from pathlib import Path


def create_directory(path: str) -> None:
    """
    Creates a directory at the given path if it doesn't exist.

    Args:
        path (str): Path of the directory to create.
    """
    try:
        Path(path).mkdir(parents=True, exist_ok=True)
        print(f"Directory created (or already exists): {os.path.abspath(path)}")
    except Exception as e:
        print(f"Failed to create directory: {e}")


if __name__ == "__main__":
    # Example directory to create
    folder_name = "example_folder/subfolder"
    create_directory(folder_name)
