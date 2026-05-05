import re


NAME_PATTERN = r"^[A-Za-z ]+$"
EMAIL_PATTERN = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
PHONE_PATTERN = r"^[0-9]{10}$"


def validate_form(name, email, phone):
    """Validate name, email, and phone number fields."""
    try:
        if not name or not email or not phone:
            raise ValueError("Missing input value.")

        if not re.match(NAME_PATTERN, name):
            raise ValueError("Invalid name.")

        if not re.match(EMAIL_PATTERN, email):
            raise ValueError("Invalid email.")

        if not re.match(PHONE_PATTERN, phone):
            raise ValueError("Invalid phone number.")
    except ValueError as error:
        return f"Error: {error}"

    return "Valid inputs."


if __name__ == "__main__":
    print(validate_form("Alex", "alex@corp.com", "9876543210"))
