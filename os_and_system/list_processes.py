"""
list_processes.py

Lists running system processes with their PID, name, and status.
Works on Windows, macOS, and Linux.
"""

import psutil


def list_processes(limit: int = 15) -> None:
    """
    Lists running processes (limited to the first `limit` entries).

    Args:
        limit (int): Maximum number of processes to list.
    """
    print(f"{'PID':>6}  {'Name':<30}  {'Status'}")
    print("-" * 50)

    count = 0
    for proc in psutil.process_iter(['pid', 'name', 'status']):
        try:
            print(f"{proc.info['pid']:>6}  {proc.info['name']:<30}  {proc.info['status']}")
            count += 1
            if count >= limit:
                break
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue


if __name__ == "__main__":
    list_processes(limit=20)
