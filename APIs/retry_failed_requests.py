import time


def call_api_with_retries(api_call, max_retries=3):
    """Retry a failed API call with exponential backoff."""
    for retry_count in range(max_retries):
        try:
            api_call()
            return f"Success after {retry_count + 1} attempts"
        except Exception:
            if retry_count == max_retries - 1:
                return "API request failed."

            time.sleep(2**retry_count)


if __name__ == "__main__":
    attempts = {"count": 0}

    def unstable_api():
        attempts["count"] += 1
        if attempts["count"] < 3:
            raise RuntimeError("Server error")

    print(call_api_with_retries(unstable_api))
