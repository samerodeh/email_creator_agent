import random
import string
import secrets


def generate_username(length: int = 12) -> str:
    """
    Generate a Gmail-safe username:
    - Starts with a letter
    - Contains letters (mixed case) and digits
    - No special characters that Gmail might reject
    """
    letters = string.ascii_letters  # a-zA-Z
    letters_and_digits = string.ascii_letters + string.digits

    first_char = random.choice(letters)
    remaining = "".join(secrets.choice(letters_and_digits) for _ in range(length - 1))
    return first_char + remaining


def generate_password(length: int = 16) -> str:
    """
    Generate a strong password with:
    - Uppercase, lowercase, digits, and symbols
    """
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(chars) for _ in range(length))

