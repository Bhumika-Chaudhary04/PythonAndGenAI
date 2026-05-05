import re


LOG_PATTERN = (
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})"
    r" - "
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3})"
)


def extract_log_details(lines):
    """Extract timestamps and IP addresses while ignoring invalid lines."""
    results = []

    for line in lines:
        try:
            match = re.search(LOG_PATTERN, line)

            if not match:
                raise ValueError("Invalid log line.")

            timestamp = match.group("timestamp")
            ip_address = match.group("ip")
            results.append(f"Timestamp: {timestamp} | IP: {ip_address}")
        except ValueError:
            continue

    return results


if __name__ == "__main__":
    log_lines = [
        "2025-01-01 10:30:00 - 192.168.0.10",
        "Invalid data line",
        "2025-01-02 11:00:00 - 10.0.0.5",
    ]

    for result in extract_log_details(log_lines):
        print(result)
