def clean_csv_text(text):
    text = text.strip()
    text = text.replace("!!", "")
    text = text.replace(",,", ",")

    parts = text.split(",")
    cleaned_parts = []

    for part in parts:
        cleaned_parts.append(part.strip())

    return ", ".join(cleaned_parts)


if __name__ == "__main__":
    print(clean_csv_text("John,, Doe!!, New York "))
