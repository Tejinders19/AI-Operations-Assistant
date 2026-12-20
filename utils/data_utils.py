"""Common helpers for reading and writing the project's local JSON data."""

import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"

def load_json(file_name):
    """Load a JSON file from the data folder."""
    file_path = DATA_DIR / file_name

    if not file_path.exists():
        raise FileNotFoundError(f"Data file not found: {file_path}")

    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)

def save_json(file_name, data):
    """Save data to a JSON file in the data folder."""
    file_path = DATA_DIR / file_name

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)
