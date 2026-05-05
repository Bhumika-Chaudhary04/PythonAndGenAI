from pathlib import Path


def read_file_with_fallback(file_name):
    """Read a file or create it if it does not exist."""
    file_path = Path(file_name)

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write("")

        return "File not found. Creating a new file..."


if __name__ == "__main__":
    config_file = Path(__file__).with_name("config.txt")

    print(read_file_with_fallback(config_file))
