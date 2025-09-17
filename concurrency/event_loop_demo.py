"""
event_loop_demo.py

A simple demonstration of Python's asyncio event loop. This script shows how multiple
coroutines run concurrently using the event loop, even though each awaits some delay.
"""

import asyncio
import time


async def say_after(delay: int, message: str):
    """
    Waits for a given delay, then prints a message.

    Args:
        delay (int): Time to wait in seconds.
        message (str): Message to print after the delay.
    """
    await asyncio.sleep(delay)
    print(f"[{time.strftime('%X')}] {message}")


async def main():
    """
    Demonstrates concurrent coroutine execution using asyncio's event loop.
    """
    print(f"[{time.strftime('%X')}] Starting event loop")

    # Schedule two tasks to run concurrently
    task1 = asyncio.create_task(say_after(2, "Hello"))
    task2 = asyncio.create_task(say_after(3, "World"))

    print(f"[{time.strftime('%X')}] Tasks scheduled, waiting...")

    # Wait for both tasks to complete
    await task1
    await task2

    print(f"[{time.strftime('%X')}] All tasks completed")


if __name__ == "__main__":
    asyncio.run(main())
