import multiprocessing


def process_file(file_name):
    """Simulate processing one file."""
    return f"Processed {file_name}"


if __name__ == "__main__":
    files = ["file1", "file2", "file3"]

    with multiprocessing.Pool() as pool:
        results = pool.map(process_file, files)

    for result in results:
        print(result)
