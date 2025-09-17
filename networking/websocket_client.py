"""
websocket_client.py

Connects to a WebSocket server, sends a message, and prints the response.
"""

import asyncio
import websockets


async def run_websocket_client(uri: str = "ws://localhost:8765", message: str = "Hello WebSocket!"):
    """
    Connects to a WebSocket server, sends a message, and receives a response.

    Args:
        uri (str): The WebSocket server URI (e.g., ws://localhost:8765).
        message (str): Message to send.
    """
    try:
        async with websockets.connect(uri) as websocket:
            print(f"Connected to {uri}")
            await websocket.send(message)
            print(f"Sent: {message}")

            response = await websocket.recv()
            print(f"Received: {response}")

    except Exception as e:
        print(f"WebSocket connection failed: {e}")


if __name__ == "__main__":
    asyncio.run(run_websocket_client())
