import math
import multiprocessing


def calculate_factorial(number):
    """Calculate factorial for one number."""
    return math.factorial(number)


if __name__ == "__main__":
    numbers = [5, 7, 10]

    with multiprocessing.Pool() as pool:
        results = pool.map(calculate_factorial, numbers)

    for result in results:
        print(result)
