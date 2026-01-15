# client_example.py
import requests

BASE = "http://127.0.0.1:8000"


def add_example():
    payload = {
        "name": "GreenVillage",
        "settlement_type": "village",
        "parent": "District1",
        "population": 1200,
        "budget": 50000,
        "head": "Alice"
    }
    r = requests.post(f"{BASE}/settlements/", json=payload)
    print("add:", r.status_code, r.json())


def list_all():
    r = requests.get(f"{BASE}/settlements/")
    print("list:", r.status_code, r.json())


def get_stats():
    r = requests.get(f"{BASE}/stats/")
    print("stats:", r.status_code, r.json())


def upload_csv(path):
    with open(path, "rb") as f:
        r = requests.post(f"{BASE}/load_csv/", files={"file": (path, f)})
    print("upload:", r.status_code, r.json())


if __name__ == "__main__":
    add_example()
    list_all()
    get_stats()

