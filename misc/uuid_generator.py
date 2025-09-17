"""
uuid_generator.py

Generates different types of UUIDs using Python's uuid module.
UUIDs are used for unique identifiers in databases, systems, and APIs.
"""

import uuid


def generate_uuids():
    """
    Generates and prints different types of UUIDs.
    """
    print("UUID1 (based on time and MAC address):")
    print(uuid.uuid1(), end="\n\n")

    print("UUID3 (MD5 hash of a namespace and name):")
    print(uuid.uuid3(uuid.NAMESPACE_DNS, "example.com"), end="\n\n")

    print("UUID4 (randomly generated):")
    print(uuid.uuid4(), end="\n\n")

    print("UUID5 (SHA-1 hash of a namespace and name):")
    print(uuid.uuid5(uuid.NAMESPACE_DNS, "example.com"))


if __name__ == "__main__":
    generate_uuids()
