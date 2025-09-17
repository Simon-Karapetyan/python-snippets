"""
simple_http_server.py

Starts a simple HTTP server to serve files from the current directory.
Useful for local testing, static site preview, or file sharing.
"""

import http.server
import socketserver


def start_server(port: int = 8000):
    """
    Starts an HTTP server on the given port.

    Args:
        port (int): Port number to serve on (default: 8000).
    """
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"Serving HTTP on port {port} (http://localhost:{port}/)")
        print("Press Ctrl+C to stop the server.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    start_server(port=8000)
