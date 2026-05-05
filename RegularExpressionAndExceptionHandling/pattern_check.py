import re


def check_capital_start(text):
    """Check whether a string starts with a capital letter."""
    if re.match(r"^[A-Z]", text):
        return "Starts with a capital letter."

    return "Does not start with a capital letter."


if __name__ == "__main__":
    print(check_capital_start("Python"))
