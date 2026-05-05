import time


class RateLimiter:
    """Restrict API calls within a fixed time window."""

    def __init__(self, max_requests, window_seconds):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = {}

    def allow_request(self, user_id):
        current_time = time.time()
        timestamps = self.requests.get(user_id, [])
        timestamps = [
            timestamp
            for timestamp in timestamps
            if current_time - timestamp < self.window_seconds
        ]

        if len(timestamps) >= self.max_requests:
            self.requests[user_id] = timestamps
            return "Rate Limit Exceeded"

        timestamps.append(current_time)
        self.requests[user_id] = timestamps
        return "Request Allowed"


if __name__ == "__main__":
    limiter = RateLimiter(max_requests=100, window_seconds=60)

    for _ in range(100):
        limiter.allow_request("alex")

    print(limiter.allow_request("alex"))
