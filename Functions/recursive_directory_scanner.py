import os


def scan_directory(path):
    files = []

    for item in os.listdir(path):
        item_path = os.path.join(path, item)

        if os.path.isfile(item_path):
            files.append(item_path)
        elif os.path.isdir(item_path):
            files.extend(scan_directory(item_path))

    return files

print(scan_directory("."))
