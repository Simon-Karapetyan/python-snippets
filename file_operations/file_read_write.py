"""
file_copy.py

Copies a file from source to destination using Python's `shutil` module.
Supports optional metadata preservation.
"""

import shutil
import os


def copy_file(src: str, dst: str, preserve_metadata: bool = False) -> None:
    """
    Copies a file from src to dst.

    Args:
        src (str): Source file path.
        dst (str): Destination file path.
        preserve_metadata (bool): If True, preserve file metadata (timestamps, permissions).
    """
    if not os.path.isfile(src):
        print(f"Source file does not exist: {src}")
        return

    try:
        if preserve_metadata:
            shutil.copy2(src, dst)  # copies file with metadata
        else:
            shutil.copy(src, dst)   # copies file content only

        print(f"Copied '{src}' → '{dst}' (preserve_metadata={preserve_metadata})")
    except Exception as e:
        print(f"Error copying file: {e}")


if __name__ == "__main__":
    # Example usage
    source_file = "sample.txt"
    destination_file = "sample_copy.txt"

    copy_file(source_file, destination_file, preserve_metadata=True)
