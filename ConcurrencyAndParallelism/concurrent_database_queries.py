import threading
import time


def query_database(database_name):
    """Simulate querying one database."""
    print(f"Querying {database_name}...")
    time.sleep(1)


if __name__ == "__main__":
    databases = ["DB1", "DB2", "DB3"]
    threads = []

    for database in databases:
        thread = threading.Thread(target=query_database, args=(database,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print("All queries completed.")
