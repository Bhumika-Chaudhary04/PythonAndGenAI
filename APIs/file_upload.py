def upload_file(url, file_path, request_post=None):
    """Upload a file using multipart/form-data."""
    if request_post is None:
        import requests

        request_post = requests.post

    with open(file_path, "rb") as file:
        response = request_post(url, files={"file": file})

    if response.status_code == 200:
        return "Upload Successful"

    return f"Upload Failed: {response.status_code}"


class DemoResponse:
    status_code = 200


if __name__ == "__main__":
    from pathlib import Path

    demo_file = Path(__file__).with_name("report.pdf")
    demo_file.write_bytes(b"demo pdf content")

    print(upload_file("https://api.example.com/upload", demo_file, lambda url, files: DemoResponse()))
    demo_file.unlink()
