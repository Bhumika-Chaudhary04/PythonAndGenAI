def categorize_status_codes(status_codes):
    """Categorize API status codes into client and server errors."""
    messages = []

    for status_code in status_codes:
        if 400 <= status_code < 500:
            messages.append(f"Client Error: {status_code}")
        elif 500 <= status_code < 600:
            messages.append(f"Server Error: {status_code}")

    return ", ".join(messages)


if __name__ == "__main__":
    print(categorize_status_codes([200, 401, 500]))
