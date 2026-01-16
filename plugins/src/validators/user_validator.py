# src/validators/user_validator.py
import re


EMAIL_REGEX = re.compile(r"[^@]+@[^@]+\.[^@]+")


def is_valid_user(user):
    email = user.get("email")
    return bool(email and EMAIL_REGEX.match(email))
