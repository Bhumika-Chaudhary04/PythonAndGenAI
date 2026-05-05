import csv
import re
from pathlib import Path


EMAIL_PATTERN = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"


def validate_emails_from_csv(file_name):
    """Read emails from a CSV file and validate each email using regex."""
    results = []

    try:
        with open(file_name, "r", encoding="utf-8", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                if not row:
                    continue

                email = row[0].strip()

                if re.match(EMAIL_PATTERN, email):
                    results.append(f"Valid: {email}")
                else:
                    results.append(f"Invalid: {email}")
    except FileNotFoundError:
        results.append("CSV file not found.")

    return results


if __name__ == "__main__":
    sample_file = Path(__file__).with_name("emails.csv")

    with open(sample_file, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["alex@corp.com"])
        writer.writerow(["wrong.email@"])

    for result in validate_emails_from_csv(sample_file):
        print(result)
