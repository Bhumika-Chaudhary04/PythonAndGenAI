import threading


counter = 0
counter_lock = threading.Lock()


def increment_counter(times):
    """Increment the shared counter safely using a lock."""
    global counter

    for _ in range(times):
        with counter_lock:
            counter += 1


if __name__ == "__main__":
    threads = []

    for _ in range(5):
        thread = threading.Thread(target=increment_counter, args=(1000,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print(f"Final counter: {counter}")
