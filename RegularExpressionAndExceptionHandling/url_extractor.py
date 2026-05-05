import re


def extract_urls(text):
    """Extract URLs starting with http or https."""
    return re.findall(r"https?://\S+", text)


if __name__ == "__main__":
    paragraph = "Visit https://google.com and http://github.com"

    print(extract_urls(paragraph))
