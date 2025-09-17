"""
append_to_file.py

Appends a line of text to the end of an existing file.
If the file does not exist, it will be created automatically.
"""

def append_to_file(filename: str, text: str) -> None:
    """
    Appends the given text to the specified file.

    Args:
        filename (str): Path to the file.
        text (str): Text to append (should include a newline if needed).
    """
    with open(filename, "a", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    file_path = "sample.txt"
    line = "This is a new line added to the file.\n"

    append_to_file(file_path, line)
    print(f"Appended to {file_path}: {line.strip()}")
