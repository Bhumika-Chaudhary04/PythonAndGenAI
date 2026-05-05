import threading
import time


def print_status(interval, repetitions):
    """Print a status message at fixed intervals using a thread."""
    for _ in range(repetitions):
        time.sleep(interval)
        print("System alive...")


if __name__ == "__main__":
    timer_thread = threading.Thread(target=print_status, args=(2, 2))
    timer_thread.start()
    timer_thread.join()
