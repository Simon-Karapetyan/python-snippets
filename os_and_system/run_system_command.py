"""
run_system_command.py

Executes a system command and prints the output.
Useful for automating shell tasks or interacting with the OS.
"""

import subprocess


def run_command(command: str) -> None:
    """
    Runs a shell command and prints the output.

    Args:
        command (str): The system command to execute.
    """
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        print("Command output:\n", result.stdout)
    except subprocess.CalledProcessError as e:
        print("Command failed with error:\n", e.stderr)
    except FileNotFoundError:
        print("Command not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    # Example command: change depending on OS
    command = "dir" if subprocess.os.name == "nt" else "ls -l"
    run_command(command)
