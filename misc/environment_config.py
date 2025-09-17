"""
environment_config.py

Demonstrates how to read configuration values from environment variables.
Environment variables are commonly used for secrets and environment-specific settings.
"""

import os


def get_env_variable(key: str, default: str = None) -> str:
    """
    Gets an environment variable or returns a default if not set.

    Args:
        key (str): The name of the environment variable.
        default (str, optional): Default value if the variable is not found.

    Returns:
        str: The value of the environment variable or the default.
    """
    return os.getenv(key, default)


if __name__ == "__main__":
    # Example: Reading DB config from environment variables
    db_host = get_env_variable("DB_HOST", "localhost")
    db_port = get_env_variable("DB_PORT", "5432")
    db_user = get_env_variable("DB_USER", "admin")
    db_password = get_env_variable("DB_PASSWORD", "password")

    print("Database Configuration:")
    print("  Host:", db_host)
    print("  Port:", db_port)
    print("  User:", db_user)
    print("  Password:", db_password)
