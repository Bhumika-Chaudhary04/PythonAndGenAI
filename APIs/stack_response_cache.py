def get_last_cached_response(responses):
    """Use a stack to retrieve the most recent API response."""
    response_stack = []

    for response in responses:
        response_stack.append(response)

    return f"Last Cached Response: {response_stack.pop()}"


if __name__ == "__main__":
    print(get_last_cached_response(["R1", "R2", "R3"]))
