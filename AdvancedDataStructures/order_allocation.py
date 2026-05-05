import heapq


def allocate_order(orders):
    """Allocate order using priority and timestamp."""
    heapq.heapify(orders)
    return heapq.heappop(orders)


if __name__ == "__main__":
    orders = [(1, 1001, "Express"), (2, 1002, "Standard")]

    print(allocate_order(orders))
