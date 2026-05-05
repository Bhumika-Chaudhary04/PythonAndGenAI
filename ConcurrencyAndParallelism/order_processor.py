import multiprocessing


def worker(order_queue, result_queue):
    """Process orders from a multiprocessing queue."""
    while True:
        order = order_queue.get()

        if order is None:
            break

        result_queue.put(f"Processed {order}")


if __name__ == "__main__":
    orders = ["Order1", "Order2", "Order3"]
    order_queue = multiprocessing.Queue()
    result_queue = multiprocessing.Queue()
    workers = []

    for _ in range(2):
        process = multiprocessing.Process(target=worker, args=(order_queue, result_queue))
        workers.append(process)
        process.start()

    for order in orders:
        order_queue.put(order)

    for _ in workers:
        order_queue.put(None)

    for process in workers:
        process.join()

    results = []
    while not result_queue.empty():
        results.append(result_queue.get())

    for result in sorted(results):
        print(result)
