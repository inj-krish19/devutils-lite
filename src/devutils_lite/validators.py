import re


EMAIL_REGEX = re.compile(
    r"^[\w\.-]+@[\w\.-]+\.\w+$"
)


def validate_email(email: str) -> bool:
    """
    Validate if the provided string is a valid email address.
    """
    if not isinstance(email, str):
        return False

    return bool(EMAIL_REGEX.match(email))