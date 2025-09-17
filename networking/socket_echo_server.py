"""
socket_echo_server.py

A simple TCP echo server that listens for incoming client connections.
It receives messages and echoes them back to the sender.
"""

import socket


def run_echo_server(host: str = "localhost", port: int = 65432):
    """
    Starts an echo server that listens on the specified host and port.

    Args:
        host (str): Host/IP address to bind the server to.
        port (int): Port number to listen on.
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((host, port))
        server_socket.listen()
        print(f"Echo server is listening on {host}:{port}...")

        while True:
            conn, addr = server_socket.accept()
            with conn:
                print(f"Connected by {addr}")
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break
                    print(f"Received: {data.decode()}")
                    conn.sendall(data)  # Echo back


if __name__ == "__main__":
    run_echo_server()
