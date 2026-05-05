def authenticate(url, credentials, request_post=None):
    """Send credentials to an authentication API using POST."""
    if request_post is None:
        import requests

        request_post = requests.post

    response = request_post(url, json=credentials)

    if response.status_code == 200:
        return "Authentication Successful"

    return f"Authentication Failed: {response.status_code}"


class DemoResponse:
    status_code = 401


if __name__ == "__main__":
    credentials = {"username": "alex", "password": "1234"}

    print(authenticate("https://api.example.com/login", credentials, lambda url, json: DemoResponse()))
