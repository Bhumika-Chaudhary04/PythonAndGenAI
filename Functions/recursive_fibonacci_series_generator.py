def fibonacci_number(n):
    if n <= 1:
        return n

    return fibonacci_number(n - 1) + fibonacci_number(n - 2)


def generate_fibonacci(n):
    return [fibonacci_number(index) for index in range(n)]

print(generate_fibonacci(6))
