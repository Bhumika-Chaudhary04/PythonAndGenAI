import time


def measure_time(func):
    start_time = time.perf_counter()
    result = func()
    end_time = time.perf_counter()

    duration_ms = (end_time - start_time) * 1000
    print(f"Execution time: {duration_ms:.3f} milliseconds")
    return result

measure_time(lambda: sum(range(100000)))
