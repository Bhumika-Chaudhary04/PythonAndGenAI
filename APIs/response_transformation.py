def flatten_json(data):
    """Flatten nested JSON into a simplified dictionary."""
    flattened = {}

    for key, value in data.items():
        if isinstance(value, dict):
            flattened.update(flatten_json(value))
        else:
            flattened[key] = value

    return flattened


if __name__ == "__main__":
    print(flatten_json({"user": {"name": "Alex", "id": 1}}))
