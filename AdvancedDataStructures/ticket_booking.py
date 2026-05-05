import heapq


def process_ticket_booking(customers):
    """Process customers by priority, preserving arrival order for ties."""
    priority_queue = []

    for arrival_order, (customer_type, priority) in enumerate(customers):
        heapq.heappush(priority_queue, (priority, arrival_order, customer_type))

    priority, arrival_order, customer_type = heapq.heappop(priority_queue)
    return f"Processing {customer_type}"


if __name__ == "__main__":
    customers = [("VIP", 1), ("Regular", 3)]

    print(process_ticket_booking(customers))
