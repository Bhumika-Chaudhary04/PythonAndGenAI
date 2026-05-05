from datetime import datetime, timedelta
import secrets


def rotate_key_if_expired(api_key_record):
    """Generate a new API key when the current key is expired."""
    expiry_date = datetime.strptime(api_key_record["expires"], "%Y-%m-%d")

    if expiry_date <= datetime.now():
        new_key = secrets.token_hex(3)
        api_key_record["key"] = new_key
        api_key_record["expires"] = (datetime.now() + timedelta(days=30)).strftime(
            "%Y-%m-%d"
        )
        return f"New Key Generated: {new_key}"

    return "Current Key Still Valid"


if __name__ == "__main__":
    key_record = {"key": "abc123", "expires": "2025-11-07"}

    print(rotate_key_if_expired(key_record))
