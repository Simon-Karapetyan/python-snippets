"""
file_rename.py

Renames a file from an old name to a new name using `os.rename()`.
"""

import os


def rename_file(old_name: str, new_name: str) -> None:
    """
    Renames a file from old_name to new_name.

    Args:
        old_name (str): Current filename.
        new_name (str): New filename to rename to.
    """
    if not os.path.isfile(old_name):
        print(f"File not found: {old_name}")
        return

    if os.path.exists(new_name):
        print(f"A file with the new name already exists: {new_name}")
        return

    try:
        os.rename(old_name, new_name)
        print(f"Renamed '{old_name}' → '{new_name}'")
    except Exception as e:
        print(f"Error renaming file: {e}")


if __name__ == "__main__":
    original = "sample.txt"
    renamed = "renamed_sample.txt"

    rename_file(original, renamed)
