"""
command_line_arguments.py

Demonstrates how to access and use command-line arguments in Python using sys.argv.

Usage:
    python command_line_arguments.py arg1 arg2 ...
"""

import sys


def main():
    args = sys.argv[1:]  # Exclude the script name
    if not args:
        print("No arguments provided.")
        print("Usage: python command_line_arguments.py arg1 arg2 ...")
        return

    print(f"Number of arguments: {len(args)}")
    print("Arguments:")
    for i, arg in enumerate(args, start=1):
        print(f"  {i}: {arg}")


if __name__ == "__main__":
    main()
