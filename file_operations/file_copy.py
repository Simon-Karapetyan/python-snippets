"""
file_copy.py

Demonstrates how to copy a file using Python's `shutil` module.
Preserves file contents and optionally metadata.
"""

import shutil
import os


def copy_file(source: str, destination: str, preserve_metadata: bool = False) -> None:
    """
    Copies a file from source to destination.

    Args:
        source (str): Path to the source file.
        destination (str): Path to the destination file.
        preserve_metadata (bool): If True, use copy2() to preserve metadata.
    """
    if not os.path.isfile(source):
        print(f"Source file not found: {source}")
        return

    try:
        if preserve_metadata:
            shutil.copy2(source, destination)  # copies content + metadata
        else:
            shutil.copy(source, destination)   # copies content only
        print(f"Copied to: {destination}")
    except Exception as e:
        print(f"Failed to copy file: {e}")


if __name__ == "__main__":
    src = "sample.txt"
    dst = "sample_copy.txt"

    copy_file(src, dst, preserve_metadata=True)
