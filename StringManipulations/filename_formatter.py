def format_filename(filename):
    return filename.strip().replace(" ", "_").replace("_.", ".").lower()


if __name__ == "__main__":
    print(format_filename("My Report FINAL .txt"))
