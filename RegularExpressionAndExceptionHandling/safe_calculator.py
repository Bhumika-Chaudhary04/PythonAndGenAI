def divide_numbers(numerator, denominator):
    """Divide two values and handle zero or non-numeric input safely."""
    try:
        result = numerator / denominator
    except ZeroDivisionError:
        return "Error: Cannot divide by zero."
    except TypeError:
        return "Error: Invalid input type."

    return result


if __name__ == "__main__":
    print(divide_numbers(10, "a"))
