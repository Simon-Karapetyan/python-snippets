"""
dns_lookup.py

Performs a DNS lookup to resolve a domain name into its corresponding IP address.
"""

import socket


def resolve_hostname(hostname: str) -> str:
    """
    Resolves a hostname to its IP address.

    Args:
        hostname (str): Domain name to resolve.

    Returns:
        str: IP address of the hostname.
    """
    try:
        ip_address = socket.gethostbyname(hostname)
        return ip_address
    except socket.gaierror:
        return "Unable to resolve domain."


if __name__ == "__main__":
    test_domains = [
        "google.com",
        "openai.com",
        "python.org",
        "invalid.domain"
    ]

    for domain in test_domains:
        ip = resolve_hostname(domain)
        print(f"{domain:20} → {ip}")
