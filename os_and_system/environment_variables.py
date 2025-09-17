"""
environment_variables.py

Demonstrates how to access, set, and use environment variables in Python.
Environment variables are often used to store config values or secrets.
"""

import os


def read_env_variable(key: str, default: str = None) -> str:
    """
    Reads an environment variable.

    Args:
        key (str): Name of the environment variable.
        default (str): Default value if the variable is not set.

    Returns:
        str: Value of the environment variable or default.
    """
    return os.getenv(key, default)


def set_env_variable(key: str, value: str) -> None:
    """
    Sets an environment variable (only for the current process).

    Args:
        key (str): Name of the environment variable.
        value (str): Value to assign.
    """
    os.environ[key] = value
    print(f"Set environment variable: {key} = {value}")


if __name__ == "__main__":
    # Set a temporary environment variable
    set_env_variable("APP_MODE", "development")

    # Read existing and non-existing environment variables
    mode = read_env_variable("APP_MODE")
    missing = read_env_variable("NOT_SET_VAR", default="fallback")

    print(f"APP_MODE = {mode}")
    print(f"NOT_SET_VAR = {missing}")
