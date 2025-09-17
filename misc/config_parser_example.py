"""
config_parser_example.py

Demonstrates how to use configparser to read configuration from an INI file.
INI files are simple key-value structured config files with section headers.
"""

import configparser
from pathlib import Path


def load_config(path: str) -> configparser.ConfigParser:
    """
    Loads a configuration file.

    Args:
        path (str): Path to the .ini configuration file.

    Returns:
        ConfigParser: Parsed configuration object.
    """
    config = configparser.ConfigParser()
    config.read(path)
    return config


if __name__ == "__main__":
    # Example INI file path
    config_file = "settings.ini"

    # Check if file exists
    if not Path(config_file).exists():
        print(f"Config file '{config_file}' not found. Create it with example contents like:")
        print("""
[database]
host = localhost
port = 5432
user = admin
password = secret

[app]
debug = true
        """)
    else:
        config = load_config(config_file)

        # Access values
        db_host = config.get("database", "host", fallback="127.0.0.1")
        db_port = config.getint("database", "port", fallback=3306)
        debug_mode = config.getboolean("app", "debug", fallback=False)

        print("Database Host:", db_host)
        print("Database Port:", db_port)
        print("Debug Mode:", debug_mode)
