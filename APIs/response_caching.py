class APICache:
    """Cache API responses by endpoint."""

    def __init__(self):
        self.cache = {}

    def fetch(self, endpoint):
        if endpoint in self.cache:
            return "Response served from cache."

        self.cache[endpoint] = f"Response for {endpoint}"
        return self.cache[endpoint]


if __name__ == "__main__":
    cache = APICache()
    cache.fetch("/users")

    print(cache.fetch("/users"))
