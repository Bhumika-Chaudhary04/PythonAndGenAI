def compress_text(text):
    if not text:
        return ""

    compressed = ""
    count = 1

    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            count += 1
        else:
            compressed += text[i - 1] + str(count)
            count = 1

    compressed += text[-1] + str(count)

    return compressed


if __name__ == "__main__":
    print(compress_text("aaabbcdddd"))
