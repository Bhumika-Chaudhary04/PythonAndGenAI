import heapq


def schedule_tasks(tasks):
    """Process tasks using a priority queue."""
    heapq.heapify(tasks)
    priority, task_name = heapq.heappop(tasks)
    return f"Processing: {task_name}"


if __name__ == "__main__":
    tasks = [(2, "Low"), (1, "High"), (3, "Medium")]

    print(schedule_tasks(tasks))
