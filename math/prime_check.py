"""
prime_check.py

Checks whether a given number is a prime number.

A prime number is a natural number greater than 1 that has no positive divisors other than 1 and itself.
"""


def is_prime(n: int) -> bool:
    """
    Determines whether a number is prime.

    Args:
        n (int): The number to check.

    Returns:
        bool: True if n is prime, False otherwise.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    # Check for factors up to √n
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


if __name__ == "__main__":
    test_numbers = [0, 1, 2, 3, 4, 5, 17, 25, 97, 100]

    for num in test_numbers:
        print(f"{num} is prime? {is_prime(num)}")
