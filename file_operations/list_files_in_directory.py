"""
list_files_in_directory.py

Lists all files in a specified directory.
Optionally filters files by extension.
"""

import os
from pathlib import Path
from typing import List


def list_files_os(directory: str, extension: str = "") -> List[str]:
    """
    Lists files in a directory using the os module.

    Args:
        directory (str): Path to the directory.
        extension (str): Optional file extension filter (e.g., '.txt').

    Returns:
        List[str]: List of file names matching the criteria.
    """
    try:
        return [
            f for f in os.listdir(directory)
            if os.path.isfile(os.path.join(directory, f)) and f.endswith(extension)
        ]
    except FileNotFoundError:
        print(f"Directory not found: {directory}")
        return []


def list_files_pathlib(directory: str, extension: str = "") -> List[str]:
    """
    Lists files in a directory using pathlib.

    Args:
        directory (str): Path to the directory.
        extension (str): Optional file extension filter (e.g., '.py').

    Returns:
        List[str]: List of file names matching the criteria.
    """
    try:
        path = Path(directory)
        return [f.name for f in path.iterdir() if f.is_file() and f.name.endswith(extension)]
    except FileNotFoundError:
        print(f"Directory not found: {directory}")
        return []


if __name__ == "__main__":
    dir_path = "."  # current directory
    ext = ".py"

    print("Files (using os):")
    for file in list_files_os(dir_path, ext):
        print("-", file)

    print("\nFiles (using pathlib):")
    for file in list_files_pathlib(dir_path, ext):
        print("-", file)
