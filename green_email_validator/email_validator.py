import re

def is_valid_email(email):

    if not isinstance(email, str):
        return False

    if email == "" or email != email.strip():
        return False

    if email.count("@") != 1:
        return False

    username, domain = email.split("@")

    if not username or not domain:
        return False

    if ".." in email:
        return False

    if username.startswith(".") or username.endswith("."):
        return False

    if not re.fullmatch(r"[A-Za-z0-9._%+-]+", username):
        return False

    pattern = r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,}"

    if not re.fullmatch(pattern, domain):
        return False

    return True