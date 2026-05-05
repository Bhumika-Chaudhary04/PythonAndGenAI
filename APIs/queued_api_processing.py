import queue
import threading


def process_requests(requests):
    """Process API requests in FIFO order."""
    request_queue = queue.Queue()
    processed = []

    for request in requests:
        request_queue.put(request)

    def worker():
        while not request_queue.empty():
            processed.append(request_queue.get())
            request_queue.task_done()

    thread = threading.Thread(target=worker)
    thread.start()
    thread.join()

    return "Processed: " + " -> ".join(processed)


if __name__ == "__main__":
    print(process_requests(["Req1", "Req2", "Req3"]))
