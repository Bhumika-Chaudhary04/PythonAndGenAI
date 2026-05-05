import re


def clean_data(text):
    """Remove unwanted characters from input text."""
    try:
        cleaned_text = re.sub(r"[^a-zA-Z0-9: ]", "", text)
    except TypeError:
        return "Error: Unreadable data."

    return f"Cleaned Data: {cleaned_text}"


if __name__ == "__main__":
    print(clean_data("Na#me: A$le%x"))
