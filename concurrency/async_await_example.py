"""
async_await_example.py

A simple example demonstrating asynchronous programming in Python using `async` and `await`.
This script simulates fetching data from two different sources concurrently, using `asyncio`.
"""

import asyncio
import random


async def fetch_data_from_api(name: str, delay: int) -> str:
    """
    Simulates fetching data from an API.

    Args:
        name (str): Name of the API or task.
        delay (int): Simulated delay in seconds.

    Returns:
        str: A success message after waiting for the given delay.
    """
    print(f"[{name}] Started fetching...")
    await asyncio.sleep(delay)
    print(f"[{name}] Finished fetching after {delay} seconds.")
    return f"{name} data"


async def main():
    """
    The main asynchronous function that runs multiple fetch tasks concurrently.
    """
    # Simulate random delay for each API fetch
    delay1 = random.randint(1, 3)
    delay2 = random.randint(1, 3)

    # Schedule the tasks concurrently
    task1 = asyncio.create_task(fetch_data_from_api("API_1", delay1))
    task2 = asyncio.create_task(fetch_data_from_api("API_2", delay2))

    print("Fetching data concurrently...")

    # Await the results
    result1 = await task1
    result2 = await task2

    print("All data fetched!")
    print(f"Result 1: {result1}")
    print(f"Result 2: {result2}")


if __name__ == "__main__":
    # Python 3.7+ syntax for running asyncio code
    asyncio.run(main())
