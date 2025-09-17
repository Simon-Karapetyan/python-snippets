"""
progress_bar_cli.py

Displays a simple CLI progress bar for visualizing task progress in the terminal.
This example uses built-in functionality (no third-party libraries).
"""

import sys
import time


def print_progress_bar(iteration: int, total: int, length: int = 40) -> None:
    """
    Prints a CLI progress bar.

    Args:
        iteration (int): Current iteration (step).
        total (int): Total iterations (100% complete).
        length (int): Character length of the bar.
    """
    percent = (iteration / total) * 100
    filled_length = int(length * iteration // total)
    bar = "█" * filled_length + "-" * (length - filled_length)
    sys.stdout.write(f"\rProgress |{bar}| {percent:6.2f}%")
    sys.stdout.flush()

    if iteration == total:
        sys.stdout.write("\n")


if __name__ == "__main__":
    total_steps = 100

    print("Starting task with progress bar...\n")
    for i in range(total_steps + 1):
        print_progress_bar(i, total_steps)
        time.sleep(0.03)  # Simulate work (30ms delay per step)
