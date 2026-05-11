from uuid import uuid4

DEFAULT_PASSWORD = "Password123!"
DEFAULT_USER_NAME = "Auto Tester"


def generate_unique_email():
    return f"selenium_{uuid4().hex[:10]}@example.com"
