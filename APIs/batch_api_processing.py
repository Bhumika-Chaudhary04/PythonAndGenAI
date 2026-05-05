from concurrent.futures import ThreadPoolExecutor


def fetch_endpoint(endpoint):
    """Simulate one API request."""
    return {"endpoint": endpoint, "status": "ok"}


def process_batch(endpoints):
    """Send API requests concurrently and aggregate results."""
    with ThreadPoolExecutor() as executor:
        responses = list(executor.map(fetch_endpoint, endpoints))

    return f"Batch Completed: {len(responses)} Responses Combined"


if __name__ == "__main__":
    print(process_batch(["/users", "/roles", "/departments"]))
