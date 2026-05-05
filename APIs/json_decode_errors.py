import json
from json.decoder import JSONDecodeError


def parse_json_response(response_text):
    """Parse JSON safely and handle malformed responses."""
    try:
        return json.loads(response_text)
    except JSONDecodeError:
        return "Error: Invalid JSON response"


if __name__ == "__main__":
    print(parse_json_response("Invalid JSON received"))
