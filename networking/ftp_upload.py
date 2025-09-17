"""
ftp_upload.py

Uploads a file to an FTP server using Python's ftplib module.
Make sure the server allows FTP access and you have correct credentials.
"""

from ftplib import FTP
from pathlib import Path


def upload_file_ftp(host: str, username: str, password: str, local_file_path: str, remote_path: str) -> None:
    """
    Uploads a local file to an FTP server.

    Args:
        host (str): FTP server hostname or IP.
        username (str): FTP login username.
        password (str): FTP login password.
        local_file_path (str): Path to the local file to upload.
        remote_path (str): Remote path on the FTP server to save the file.
    """
    try:
        with FTP(host) as ftp:
            ftp.login(user=username, passwd=password)
            print(f"Connected to FTP server: {host}")

            with open(local_file_path, "rb") as file:
                ftp.storbinary(f"STOR {remote_path}", file)

            print(f"Uploaded '{local_file_path}' to '{remote_path}'")

    except Exception as e:
        print(f"FTP upload failed: {e}")


if __name__ == "__main__":
    # Replace with actual FTP credentials and file paths
    FTP_HOST = "ftp.example.com"
    FTP_USER = "your_username"
    FTP_PASS = "your_password"
    LOCAL_FILE = "example.txt"
    REMOTE_FILE = "uploads/example.txt"

    # Check if local file exists
    if Path(LOCAL_FILE).exists():
        upload_file_ftp(FTP_HOST, FTP_USER, FTP_PASS, LOCAL_FILE, REMOTE_FILE)
    else:
        print(f"Local file not found: {LOCAL_FILE}")
