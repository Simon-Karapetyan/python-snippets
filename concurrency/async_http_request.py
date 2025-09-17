"""
async_http_request.py

This script demonstrates how to perform asynchronous HTTP requests using `aiohttp` and `asyncio`.
We fetch multiple URLs concurrently, which speeds up the total execution compared to synchronous requests.
"""

import asyncio
import aiohttp
from typing import List


async def fetch(session: aiohttp.ClientSession, url: str) -> str:
    """
    Fetch the content of a given URL using an aiohttp session.

    Args:
        session (aiohttp.ClientSession): The HTTP session.
        url (str): The URL to fetch.

    Returns:
        str: The first 100 characters of the response content (for brevity).
    """
    try:
        async with session.get(url) as response:
            response.raise_for_status()
            content = await response.text()
            print(f"[SUCCESS] Fetched {url}")
            return content[:100]
    except Exception as e:
        print(f"[ERROR] Failed to fetch {url}: {e}")
        return ""


async def fetch_all(urls: List[str]) -> List[str]:
    """
    Perform asynchronous fetch operations for a list of URLs.

    Args:
        urls (List[str]): List of URLs to fetch.

    Returns:
        List[str]: List of partial contents fetched from each URL.
    """
    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, url) for url in urls]
        return await asyncio.gather(*tasks)


if __name__ == "__main__":
    urls_to_fetch = [
        "https://httpbin.org/delay/2",
        "https://jsonplaceholder.typicode.com/posts/1",
        "https://jsonplaceholder.typicode.com/users/1",
        "https://httpbin.org/uuid"
    ]

    print("Fetching URLs asynchronously...\n")
    results = asyncio.run(fetch_all(urls_to_fetch))

    print("\n--- Response Previews ---")
    for i, result in enumerate(results):
        print(f"\n[{i + 1}] {urls_to_fetch[i]}:\n{result}")
