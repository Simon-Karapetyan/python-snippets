"""
count_lines_in_file.py

Counts the number of lines in a given text file.
"""

def count_lines(filename: str) -> int:
    """
    Counts the number of lines in the specified file.

    Args:
        filename (str): Path to the file.

    Returns:
        int: Total number of lines in the file.
    """
    line_count = 0
    with open(filename, "r", encoding="utf-8") as f:
        for _ in f:
            line_count += 1
    return line_count


if __name__ == "__main__":
    file_path = "sample.txt"

    try:
        total = count_lines(file_path)
        print(f"{file_path} has {total} line(s).")
    except FileNotFoundError:
        print(f"File not found: {file_path}")
