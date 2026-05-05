def fetch_all_pages(total_pages):
    """Simulate fetching data from paginated API endpoints."""
    page = 1
    results = []

    while page <= total_pages:
        results.append(f"page={page}")
        page += 1

    return "Fetched all pages successfully."


if __name__ == "__main__":
    print(fetch_all_pages(total_pages=3))
