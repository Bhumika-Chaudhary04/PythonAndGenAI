def fetch_with_timeout(url, timeout=5, request_get=None):
    """Fetch an API with timeout handling."""
    if request_get is None:
        import requests

        request_get = requests.get
        timeout_error = requests.exceptions.Timeout
    else:
        timeout_error = TimeoutError

    try:
        request_get(url, timeout=timeout)
        return "Request Successful"
    except timeout_error:
        return "Request Timeout: Retrying..."


if __name__ == "__main__":
    def timeout_api(url, timeout):
        raise TimeoutError("Request timed out")

    print(fetch_with_timeout("https://api.example.com/payment", 5, timeout_api))
