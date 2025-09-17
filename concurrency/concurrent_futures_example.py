"""
concurrent_futures_example.py

This script demonstrates using `concurrent.futures.ThreadPoolExecutor` to execute
I/O-bound tasks concurrently. It simulates downloading data with sleep delays to
illustrate parallel execution.

Use case: Suitable for I/O-bound operations like API requests, file downloads, etc.
"""

import concurrent.futures
import time
import random


def download_file(file_id: int) -> str:
    """
    Simulates downloading a file by sleeping for a random amount of time.

    Args:
        file_id (int): Identifier for the simulated file.

    Returns:
        str: Status message indicating download completion.
    """
    delay = random.randint(1, 4)
    print(f"Starting download for File-{file_id} (delay: {delay}s)")
    time.sleep(delay)
    return f"File-{file_id} downloaded in {delay} seconds."


def main():
    """
    Executes multiple simulated downloads concurrently using ThreadPoolExecutor.
    """
    file_ids = range(1, 6)  # Simulate 5 files to download

    start_time = time.time()

    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        # Submit tasks and collect future objects
        futures = [executor.submit(download_file, file_id) for file_id in file_ids]

        # Wait for all futures to complete and print results
        for future in concurrent.futures.as_completed(futures):
            print(future.result())

    end_time = time.time()
    print(f"\nTotal time taken: {round(end_time - start_time, 2)} seconds")


if __name__ == "__main__":
    main()
