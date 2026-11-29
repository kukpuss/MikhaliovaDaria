import pytest

from logic import (
    add_record,
    delete_record,
    find_records,
    next_id,
    set_completed,
    statistics,
    validate_records,
)


def make_records():
    return [
        {"id": 1, "title": "Основная задача", "category": "учёба", "amount": 4, "completed": False},
        {"id": 2, "title": "Дополнительная задача", "category": "учёба", "amount": 2, "completed": True},
    ]


def test_validate_ok():
    validate_records(make_records())
    validate_records([])


@pytest.mark.parametrize("bad", [
    {},
    [{"id": 1, "title": "A", "category": "B", "amount": 1}],
    [{"id": 1, "title": "A", "category": "B", "amount": -1, "completed": False}],
    [{"id": 1, "title": "A", "category": "B", "amount": True, "completed": False}],
    [{"id": 1, "title": "  ", "category": "B", "amount": 1, "completed": False}],
    [{"id": True, "title": "A", "category": "B", "amount": 1, "completed": False}],
    [{"id": 1, "title": "A", "category": "B", "amount": 1, "completed": "false"}],
    [{"id": 1, "title": "A", "category": "B", "amount": 1, "completed": False},
     {"id": 1, "title": "C", "category": "D", "amount": 2, "completed": True}],
])
def test_validate_bad(bad):
    with pytest.raises(ValueError):
        validate_records(bad)


def test_add_and_next_id():
    records = make_records()
    rec = add_record(records, "  Python  ", "  ИТ  ", 3)
    assert rec["id"] == 3
    assert rec["title"] == "Python"
    assert rec["category"] == "ИТ"
    assert rec["completed"] is False
    assert len(records) == 3


def test_next_id_empty_and_after_delete():
    assert next_id([]) == 1
    records = make_records()
    delete_record(records, 1)
    assert next_id(records) == 3  # id 2 сохранился, новый будет 3


def test_find_case_insensitive():
    records = make_records()
    assert [r["id"] for r in find_records(records, "PY")] == [1, 2]
    assert find_records(records, "zzz") == []
    with pytest.raises(ValueError):
        find_records(records, "   ")


def test_set_completed():
    records = make_records()
    assert set_completed(records, 1, True) is True
    assert records[0]["completed"] is True
    assert set_completed(records, 999, True) is False


def test_delete_record():
    records = make_records()
    assert delete_record(records, 1) is True
    assert [r["id"] for r in records] == [2]
    assert delete_record(records, 999) is False


def test_statistics_two_categories():
    records = make_records() + [
        {"id": 3, "title": "Книга", "category": "чтение", "amount": 5, "completed": True},
    ]
    stats = statistics(records)
    assert stats["total"] == 3
    assert stats["completed"] == 2
    assert stats["not_completed"] == 1
    assert stats["amount_total"] == 11
    assert stats["by_category"] == {"учёба": 6, "чтение": 5}
    # исходные данные не изменены
    assert records[0]["completed"] is False


def test_statistics_empty():
    stats = statistics([])
    assert stats == {
        "total": 0,
        "completed": 0,
        "not_completed": 0,
        "amount_total": 0,
        "by_category": {},
    }