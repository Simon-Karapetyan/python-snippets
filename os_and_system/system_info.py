"""
system_info.py

Displays basic system information including OS, CPU, memory, and architecture.
Works on Windows, macOS, and Linux.
"""

import platform
import os

try:
    import psutil
except ImportError:
    psutil = None


def get_system_info() -> dict:
    """Gathers system-related information."""
    return {
        "OS": platform.system(),
        "OS Version": platform.version(),
        "OS Release": platform.release(),
        "Architecture": platform.machine(),
        "Processor": platform.processor() or "N/A",
        "CPU Count": os.cpu_count(),
        "RAM (GB)": round(psutil.virtual_memory().total / (1024 ** 3), 2) if psutil else "psutil not installed",
        "Python Version": platform.python_version()
    }


if __name__ == "__main__":
    info = get_system_info()
    print("System Information:")
    print("-" * 40)
    for key, value in info.items():
        print(f"{key:15}: {value}")
