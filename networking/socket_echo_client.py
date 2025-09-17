"""
socket_echo_client.py

A simple TCP client that connects to an echo server,
sends a message, and prints the response.
"""

import socket


def run_echo_client(host: str = "localhost", port: int = 65432, message: str = "Hello, Server!"):
    """
    Connects to an echo server, sends a message, and prints the response.

    Args:
        host (str): Server hostname or IP address.
        port (int): Port number to connect to.
        message (str): Message to send to the server.
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        try:
            client_socket.connect((host, port))
            print(f"Connected to server at {host}:{port}")
            client_socket.sendall(message.encode())
            data = client_socket.recv(1024)
            print("Received from server:", data.decode())
        except ConnectionRefusedError:
            print("Failed to connect. Is the server running?")


if __name__ == "__main__":
    run_echo_client()
