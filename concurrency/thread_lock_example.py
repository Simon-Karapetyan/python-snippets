"""
thread_lock_example.py

Demonstrates the use of `threading.Lock` to prevent race conditions when multiple threads
access and modify shared data. This example shows threads incrementing a shared counter safely.
"""

import threading
import time

# Shared resource
counter = 0

# A lock to synchronize access to the shared counter
lock = threading.Lock()


def increment_counter(thread_id: int, num_iterations: int):
    """
    Safely increments the global counter.

    Args:
        thread_id (int): ID of the thread (for logging).
        num_iterations (int): Number of times to increment the counter.
    """
    global counter
    for _ in range(num_iterations):
        with lock:
            temp = counter
            time.sleep(0.001)  # Simulate a small delay (makes race condition more likely)
            counter = temp + 1
        # Optional: print(f"[Thread-{thread_id}] incremented counter to {counter}")


def main():
    """
    Starts multiple threads that increment a shared counter using a lock.
    """
    global counter
    counter = 0  # Reset before starting

    num_threads = 5
    increments_per_thread = 1000

    threads = []

    for i in range(num_threads):
        t = threading.Thread(target=increment_counter, args=(i + 1, increments_per_thread))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    print(f"Final counter value: {counter}")
    expected = num_threads * increments_per_thread
    print(f"Expected counter value: {expected}")
    print("Race condition avoided!" if counter == expected else "Race condition occurred!")


if __name__ == "__main__":
    main()
