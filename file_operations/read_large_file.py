"""
read_large_file.py

Efficiently reads a large text file line by line using a generator pattern.
This prevents loading the entire file into memory at once.
"""

def read_large_file(filename: str):
    """
    Generator that reads a file line by line.

    Args:
        filename (str): Path to the large file.

    Yields:
        str: The next line in the file.
    """
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                yield line.rstrip('\n')  # remove trailing newline
    except FileNotFoundError:
        print(f"File not found: {filename}")


if __name__ == "__main__":
    file_path = "large_sample.txt"

    print(f"Reading file: {file_path}")
    line_count = 0

    for line in read_large_file(file_path):
        print(line)
        line_count += 1
        if line_count >= 10:
            print("... (output truncated)")
            break
