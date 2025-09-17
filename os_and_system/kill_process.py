"""
kill_process.py

Kills a process by its PID (process ID).
Use with caution — killing processes may disrupt critical system or app functionality.
"""

import os
import signal
import platform


def kill_process(pid: int) -> None:
    """
    Attempts to kill the process with the given PID.

    Args:
        pid (int): Process ID to terminate.
    """
    try:
        if platform.system() == "Windows":
            # Windows-specific: uses taskkill
            os.system(f"taskkill /PID {pid} /F")
        else:
            # Unix-like: sends SIGTERM (or use SIGKILL for force)
            os.kill(pid, signal.SIGTERM)

        print(f"Successfully attempted to kill process with PID {pid}")
    except ProcessLookupError:
        print(f"No process found with PID {pid}")
    except PermissionError:
        print(f"Permission denied when trying to kill PID {pid}")
    except Exception as e:
        print(f"Failed to kill process: {e}")


if __name__ == "__main__":
    # Example: replace with actual PID you want to terminate
    test_pid = 1234  # 🔁 Replace with a real PID
    kill_process(test_pid)
