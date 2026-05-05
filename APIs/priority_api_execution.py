import queue


def execute_by_priority(requests):
    """Execute API requests based on priority."""
    priority_queue = queue.PriorityQueue()
    execution_order = []

    for priority, endpoint in requests:
        priority_queue.put((priority, endpoint))

    while not priority_queue.empty():
        priority, endpoint = priority_queue.get()
        execution_order.append(endpoint)

    return "Execution: " + " -> ".join(execution_order)


if __name__ == "__main__":
    requests = [(1, "/critical"), (3, "/low"), (2, "/medium")]

    print(execute_by_priority(requests))
