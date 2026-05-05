def build_auth_headers(token):
    """Create Bearer token authorization headers."""
    return {"Authorization": f"Bearer {token}"}


def authorized_request(token):
    headers = build_auth_headers(token)

    if headers["Authorization"] == "Bearer abc123":
        return "Request Authorized"

    return "Request Unauthorized"


if __name__ == "__main__":
    print(authorized_request("abc123"))
