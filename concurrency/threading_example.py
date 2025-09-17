"""
threading_example.py

Demonstrates basic usage of `threading.Thread` to run multiple tasks concurrently.
Each thread performs a simple simulated task with a sleep delay.
"""

import threading
import time
import random


def worker(thread_id: int):
    """
    Simulates a task by sleeping for a random amount of time.

    Args:
        thread_id (int): Unique identifier for the thread.
    """
    delay = random.uniform(0.5, 1.5)
    print(f"[Thread-{thread_id}] Starting work (sleep {round(delay, 2)}s)")
    time.sleep(delay)
    print(f"[Thread-{thread_id}] Finished work")


def main():
    """
    Creates and starts multiple threads, then waits for all to complete.
    """
    num_threads = 5
    threads = []

    for i in range(num_threads):
        t = threading.Thread(target=worker, args=(i + 1,))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    print("All threads have finished.")


if __name__ == "__main__":
    main()
