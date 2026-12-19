import json
from pathlib import Path

DB_FILE = Path("data/database.json")

DEFAULT_DATA = {
    "users": [],
    "projects": [],
    "tasks": [],
}


def load_data():
    if not DB_FILE.exists():
        save_data(DEFAULT_DATA)
        return {k: list(v) for k, v in DEFAULT_DATA.items()}

    with open(DB_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {k: list(v) for k, v in DEFAULT_DATA.items()}


def save_data(data):
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)