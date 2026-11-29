import json
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from analysis import (
    validate_todos,
    completion_counts,
    top_users,
    leader_task_ids,
    select_tasks,
)


SAMPLE = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]



def test_counts_leaders_sample():
    counts = completion_counts(SAMPLE)
    assert counts == {5: 2, 10: 2}
    assert top_users(counts) == [5, 10]
    assert leader_task_ids(SAMPLE, top_users(counts)) == [1, 3, 4, 5]


def test_empty_and_all_incomplete():
    assert top_users(completion_counts([])) == []
    incomplete = [
        {"id": 1, "userId": 1, "title": "A", "completed": False},
        {"id": 2, "userId": 2, "title": "B", "completed": False},
    ]
    counts = completion_counts(incomplete)
    assert counts == {1: 0, 2: 0}
    assert top_users(counts) == []
    assert leader_task_ids(incomplete, []) == []


def test_single_and_multiple_leaders():
    single = [
        {"id": 1, "userId": 1, "title": "A", "completed": True},
        {"id": 2, "userId": 2, "title": "B", "completed": False},
    ]
    assert top_users(completion_counts(single)) == [1]

    multiple = [
        {"id": 1, "userId": 1, "title": "A", "completed": True},
        {"id": 2, "userId": 2, "title": "B", "completed": True},
    ]
    assert top_users(completion_counts(multiple)) == [1, 2]



def test_select_variant1():
    assert [t["id"] for t in select_tasks(SAMPLE, 5)] == [1, 2, 5]
    assert [t["id"] for t in select_tasks(SAMPLE, 10)] == [3, 4]
    assert select_tasks(SAMPLE, 999) == []
    assert select_tasks([], 5) == []


def test_select_does_not_mutate():
    before = json.dumps(SAMPLE, sort_keys=True, ensure_ascii=False)
    select_tasks(SAMPLE, 5)
    after = json.dumps(SAMPLE, sort_keys=True, ensure_ascii=False)
    assert before == after



def test_validate_rejects_bad_structures():
    cases = [
        {"a": 1},                                       # корень не список
        [{"id": 1, "userId": 1, "title": "A", "completed": True},
         {"id": 1, "userId": 1, "title": "B", "completed": True}],  # повтор id
        [{"id": 1, "title": "A", "completed": True}],               # нет userId
        [{"id": 1, "userId": 1, "title": "A", "completed": "false"}],  # строка
        [{"id": True, "userId": 1, "title": "A", "completed": True}],  # bool как id
        [{"id": 1, "userId": 1, "title": "", "completed": True}],      # пустой title
        [{"id": 1, "userId": 0, "title": "A", "completed": True}],     # userId <= 0
    ]
    for case in cases:
        with pytest.raises(ValueError):
            validate_todos(case)


def test_validate_accepts_sample_and_extra_keys():
    validate_todos(SAMPLE)
    extended = [dict(SAMPLE[0], extra="ok")] + SAMPLE[1:]
    validate_todos(extended)



def test_json_roundtrip():
    selected = select_tasks(SAMPLE, 5)
    with TemporaryDirectory() as directory:
        path = Path(directory) / "selected.json"
        path.write_text(json.dumps(selected, ensure_ascii=False), encoding="utf-8")
        restored = json.loads(path.read_text(encoding="utf-8"))
    assert restored == selected