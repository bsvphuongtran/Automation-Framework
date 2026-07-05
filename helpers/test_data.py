import csv
import json
from pathlib import Path

TEST_DATA_DIR = Path(__file__).resolve().parent.parent / "test-data"


def load_users_json() -> dict:
    with open(TEST_DATA_DIR / "users.json", encoding="utf-8") as file:
        return json.load(file)


def load_users_csv() -> list[dict]:
    with open(TEST_DATA_DIR / "users.csv", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def get_user(key: str, source: str = "json") -> dict:
    if source == "csv":
        users = {row["key"]: row for row in load_users_csv()}
        return {"username": users[key]["username"], "password": users[key]["password"]}

    users = load_users_json()
    return users[key]
