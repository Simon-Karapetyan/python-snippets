"""
check_disk_usage.py

Displays total, used, and free disk space on the current filesystem.
Useful for monitoring storage usage.
"""

import shutil
import os


def get_disk_usage(path: str = "/") -> dict:
    """
    Returns disk usage statistics for the given path.

    Args:
        path (str): Filesystem path to check (default: root '/')

    Returns:
        dict: Contains total, used, and free space in bytes.
    """
    total, used, free = shutil.disk_usage(path)
    return {
        "path": os.path.abspath(path),
        "total_gb": total / (1024 ** 3),
        "used_gb": used / (1024 ** 3),
        "free_gb": free / (1024 ** 3)
    }


if __name__ == "__main__":
    usage = get_disk_usage(".")  # Check current directory
    print(f"Disk usage for: {usage['path']}")
    print(f"  Total: {usage['total_gb']:.2f} GB")
    print(f"  Used : {usage['used_gb']:.2f} GB")
    print(f"  Free : {usage['free_gb']:.2f} GB")
