import json
from pathlib import Path

from logic import validate_records


def load_records(path):
    path = Path(path)
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
    validate_records(data)
    return data


def save_records(path, records):
    validate_records(records)
    path = Path(path)
    temp = path.with_suffix(path.suffix + ".tmp")
    with open(temp, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)
    temp.replace(path)