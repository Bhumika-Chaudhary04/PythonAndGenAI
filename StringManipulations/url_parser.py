from urllib.parse import urlparse


def parse_url(url):
    parsed = urlparse(url)
    base_url = f"{parsed.scheme}://{parsed.netloc}"
    path = parsed.path

    return base_url, path


if __name__ == "__main__":
    base_url, path = parse_url("https://example.com/products/item1")
    print("Base URL:", base_url)
    print("Path:", path)
