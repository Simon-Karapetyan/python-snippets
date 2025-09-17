"""
write_csv.py

Writes a list of dictionaries to a CSV file using Python's built-in `csv` module.
Each dictionary represents one row of data.
"""

import csv
from typing import List, Dict


def write_csv(filename: str, data: List[Dict[str, str]]) -> None:
    """
    Writes a list of dictionaries to a CSV file.

    Args:
        filename (str): Path to the output CSV file.
        data (List[Dict[str, str]]): Data to write. Each dict is one row.
    """
    if not data:
        print("No data to write.")
        return

    fieldnames = data[0].keys()

    try:
        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
        print(f"CSV written to: {filename}")
    except Exception as e:
        print(f"Failed to write CSV: {e}")


if __name__ == "__main__":
    sample_data = [
        {"name": "Alice", "age": "30", "city": "New York"},
        {"name": "Bob", "age": "25", "city": "London"},
        {"name": "Charlie", "age": "35", "city": "Paris"}
    ]

    write_csv("people.csv", sample_data)
