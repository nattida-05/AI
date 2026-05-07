import requests


def main() -> None:
    url = "http://localhost:5001/request_POST"
    payload = {"name": "Natthida", "id": "672110231"}

    response = requests.post(url, json=payload, timeout=10)

    print("Status code:", response.status_code)
    print("Response text:", response.text)


if __name__ == "__main__":
    main()
