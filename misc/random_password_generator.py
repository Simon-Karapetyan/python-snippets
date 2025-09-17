"""
random_password_generator.py

Generates a secure random password using letters, digits, and symbols.
"""

import string
import secrets


def generate_password(length: int = 12) -> str:
    """
    Generates a secure random password.

    Args:
        length (int): Desired password length. Default is 12.

    Returns:
        str: A securely generated password.
    """
    if length < 4:
        raise ValueError("Password length should be at least 4 characters.")

    characters = (
        string.ascii_letters +  # a-z, A-Z
        string.digits +         # 0-9
        string.punctuation      # !@#$%^&*()_+ etc.
    )

    return ''.join(secrets.choice(characters) for _ in range(length))


if __name__ == "__main__":
    print("Randomly generated passwords:\n")
    for size in [8, 12, 16]:
        print(f"{size}-character password: {generate_password(size)}")
