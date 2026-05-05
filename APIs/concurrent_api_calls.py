from concurrent.futures import ThreadPoolExecutor, as_completed


def fetch_api(endpoint):
    """Simulate fetching one API endpoint."""
    return f"Fetched {endpoint}"


def fetch_all(endpoints):
    """Fetch multiple API endpoints concurrently."""
    results = []

    with ThreadPoolExecutor() as executor:
        futures = [executor.submit(fetch_api, endpoint) for endpoint in endpoints]

        for future in as_completed(futures):
            results.append(future.result())

    return f"Fetched {len(results)} APIs in parallel."


if __name__ == "__main__":
    endpoints = ["/users", "/products", "/orders"]

    print(fetch_all(endpoints))
