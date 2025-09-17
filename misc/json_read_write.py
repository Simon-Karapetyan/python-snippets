"""
json_read_write.py

Demonstrates how to write a dictionary to a JSON file and read it back.
JSON is a common format for storing and exchanging structured data.
"""

import json
from pathlib import Path


def write_json(file_path: str, data: dict) -> None:
    """
    Writes a dictionary to a JSON file.

    Args:
        file_path (str): Destination path for the JSON file.
        data (dict): Data to be written.
    """
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    print(f"Data written to {file_path}")


def read_json(file_path: str) -> dict:
    """
    Reads a JSON file and returns its content as a dictionary.

    Args:
        file_path (str): Path to the JSON file.

    Returns:
        dict: Parsed JSON data.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


if __name__ == "__main__":
    file_name = "example.json"

    # Sample data to write
    sample_data = {
        "name": "Alice",
        "age": 30,
        "languages": ["English", "Spanish"],
        "is_active": True
    }

    # Write and read back
    write_json(file_name, sample_data)

    if Path(file_name).exists():
        loaded_data = read_json(file_name)
        print("Data read from file:")
        print(json.dumps(loaded_data, indent=4))
    else:
        print(f"File {file_name} not found.")
