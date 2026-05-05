def fetch_data(url, request_get=None):
    """Fetch JSON data from a REST API and return it as a dictionary."""
    if request_get is None:
        import requests

        request_get = requests.get

    response = request_get(url)
    response.raise_for_status()
    return response.json()


class DemoResponse:
    def raise_for_status(self):
        pass

    def json(self):
        return {"user": "Alex", "role": "Admin"}


if __name__ == "__main__":
    data = fetch_data("https://api.example.com/data", lambda url: DemoResponse())

    print(data)
