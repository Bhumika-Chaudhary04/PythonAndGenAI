from pathlib import Path


def log_exception():
    """Log runtime exceptions into error.log."""
    log_file = Path(__file__).with_name("error.log")

    try:
        int("abc")
    except Exception as error:
        with open(log_file, "w", encoding="utf-8") as file:
            file.write(f"{type(error).__name__}: {error}")

        return "Exception logged into error.log."


if __name__ == "__main__":
    print(log_exception())
