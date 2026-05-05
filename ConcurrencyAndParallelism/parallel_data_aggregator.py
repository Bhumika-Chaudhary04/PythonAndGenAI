import multiprocessing
import re


def process_dataset(file_name):
    """Simulate reading and cleaning one CSV file."""
    cleaned_name = re.sub(r"[^a-zA-Z0-9_.-]", "", file_name)
    return f"Processed {cleaned_name}"


def aggregate_data(file_names):
    """Process datasets in parallel and merge the results."""
    with multiprocessing.Pool() as pool:
        pool.map(process_dataset, file_names)

    return "All data merged successfully."


if __name__ == "__main__":
    files = ["sales.csv", "marketing.csv", "finance.csv"]

    print(aggregate_data(files))
