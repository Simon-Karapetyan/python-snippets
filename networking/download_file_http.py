"""
download_file_http.py

Downloads a file from a given URL and saves it locally.
Uses the requests library for streaming HTTP downloads.
"""

import requests


def download_file(url: str, output_path: str) -> None:
    """
    Downloads a file from the given URL and saves it to the specified path.

    Args:
        url (str): The URL to download from.
        output_path (str): Local path to save the downloaded file.
    """
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()

        with open(output_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

        print(f"Downloaded file saved to: {output_path}")

    except requests.exceptions.RequestException as e:
        print(f"Failed to download file: {e}")


if __name__ == "__main__":
    # Example: Download a sample image
    url = "https://via.placeholder.com/150"
    save_as = "downloaded_image.png"

    download_file(url, save_as)
