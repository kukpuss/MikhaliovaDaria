import json
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from storage import load_records, save_records


def sample():
    return [
        {"id": 1, "title": "Основная задача", "category": "учёба", "amount": 4, "completed": False},
        {"id": 2, "title": "Дополнительная задача", "category": "учёба", "amount": 2, "completed": True},
    ]


def test_roundtrip():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "data.json"
        save_records(path, sample())
        restored = load_records(path)
        assert restored == sample()


def test_missing_file():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "nope.json"
        with pytest.raises(FileNotFoundError):
            load_records(path)


def test_bad_json_keeps_file():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "data.json"
        path.write_text("{ not json", encoding="utf-8")
        with pytest.raises(json.JSONDecodeError):
            load_records(path)
        assert path.read_text(encoding="utf-8") == "{ not json"


def test_bad_structure():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "data.json"
        path.write_text(json.dumps([{"id": 1}]), encoding="utf-8")
        with pytest.raises(ValueError):
            load_records(path)


def test_save_atomic_on_error():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "data.json"
        save_records(path, sample())
        original = path.read_text(encoding="utf-8")
        bad = sample() + [{"id": 1, "title": "X", "category": "Y", "amount": 1, "completed": False}]
        with pytest.raises(ValueError):
            save_records(path, bad)
        assert path.read_text(encoding="utf-8") == original