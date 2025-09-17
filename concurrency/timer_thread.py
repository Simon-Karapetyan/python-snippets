"""
timer_thread.py

Demonstrates the use of `threading.Timer` to schedule functions to run after a delay.
This can be useful for delayed execution, reminders, timeouts, etc.
"""

import threading
import time


def greet(name: str):
    """
    Prints a greeting with the current time.

    Args:
        name (str): Name of the person to greet.
    """
    print(f"[{time.strftime('%X')}] Hello, {name}!")


def main():
    """
    Schedules a delayed greeting using threading.Timer.
    """
    print(f"[{time.strftime('%X')}] Scheduling greeting in 3 seconds...")

    timer = threading.Timer(3.0, greet, args=("Simon",))
    timer.start()

    # Do something else while waiting
    print(f"[{time.strftime('%X')}] Main thread is free to do other work...")

    # Optionally wait for timer to finish (not required)
    timer.join()
    print(f"[{time.strftime('%X')}] Timer has completed.")


if __name__ == "__main__":
    main()
