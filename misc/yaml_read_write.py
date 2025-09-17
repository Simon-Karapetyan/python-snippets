"""
yaml_read_write.py

Demonstrates how to write a dictionary to a YAML file and read it back using PyYAML.
YAML is often used for config files and human-readable structured data.
"""

import yaml
from pathlib import Path


def write_yaml(file_path: str, data: dict) -> None:
    """
    Writes a dictionary to a YAML file.

    Args:
        file_path (str): Path to the output YAML file.
        data (dict): Data to serialize.
    """
    with open(file_path, "w", encoding="utf-8") as f:
        yaml.dump(data, f, default_flow_style=False, sort_keys=False)
    print(f"Data written to {file_path}")


def read_yaml(file_path: str) -> dict:
    """
    Reads a YAML file and returns its contents as a dictionary.

    Args:
        file_path (str): Path to the YAML file.

    Returns:
        dict: Parsed YAML data.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


if __name__ == "__main__":
    file_name = "example.yaml"

    # Sample data
    config = {
        "app": {
            "name": "ExampleApp",
            "version": "1.0.0",
            "debug": True
        },
        "database": {
            "host": "localhost",
            "port": 5432,
            "user": "admin",
            "password": "secret"
        }
    }

    # Write and read back
    write_yaml(file_name, config)

    if Path(file_name).exists():
        loaded_config = read_yaml(file_name)
        print("\nYAML content loaded:")
        print(loaded_config)
    else:
        print(f"File {file_name} not found.")
