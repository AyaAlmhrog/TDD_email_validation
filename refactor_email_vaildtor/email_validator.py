import re

USERNAME_PATTERN = r"[A-Za-z0-9._%+-]+"

DOMAIN_PATTERN = (
    r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+"
    r"[A-Za-z]{2,}"
)


def is_valid_username(username):
    if not username:
        return False

    if username.startswith(".") or username.endswith("."):
        return False

    if ".." in username:
        return False

    return bool(re.fullmatch(USERNAME_PATTERN, username))


def is_valid_domain(domain):
    return bool(re.fullmatch(DOMAIN_PATTERN, domain))


def is_valid_email(email):

    if not isinstance(email, str):
        return False

    if not email or email != email.strip():
        return False

    if email.count("@") != 1:
        return False

    username, domain = email.split("@")

    return (
        is_valid_username(username)
        and is_valid_domain(domain)
    )