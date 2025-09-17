"""
ping_host.py

Pings a hostname or IP address to check if it's reachable.
Supports both Windows and Unix-based systems.
"""

import platform
import subprocess


def ping(host: str, count: int = 4) -> bool:
    """
    Pings a host and prints the result.

    Args:
        host (str): Hostname or IP to ping.
        count (int): Number of ping attempts.

    Returns:
        bool: True if ping succeeds, False otherwise.
    """
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, str(count), host]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        print(result.stdout)
        return result.returncode == 0
    except Exception as e:
        print(f"Ping failed: {e}")
        return False


if __name__ == "__main__":
    targets = ["google.com", "8.8.8.8", "invalid.host"]

    for target in targets:
        print(f"Pinging {target}...")
        success = ping(target)
        print("Success ✅\n" if success else "Failed ❌\n")
