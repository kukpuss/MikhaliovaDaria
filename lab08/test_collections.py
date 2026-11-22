import collections_lab as lab


def test_word_counts_basic():
    assert lab.word_counts("Python, python! SQL") == {"python": 2, "sql": 1}


def test_word_counts_punctuation_only():
    assert lab.word_counts("!!!") == {}


def test_word_counts_empty():
    assert lab.word_counts("") == {}


def test_sorted_word_pairs():
    assert lab.sorted_word_pairs("Python, python! SQL") == [
        ("python", 2), ("sql", 1)
    ]


def test_common_topics():
    first = ["python", "sql", "python"]
    second = ["sql", "git"]
    assert lab.common_topics(first, second) == ["sql"]


def test_all_topics():
    first = ["python", "sql", "python"]
    second = ["sql", "git"]
    assert lab.all_topics(first, second) == ["git", "python", "sql"]


def test_common_topics_empty():
    assert lab.common_topics([], ["sql", "git"]) == []
    assert lab.common_topics(["python"], []) == []


def test_all_topics_empty():
    assert lab.all_topics([], ["sql", "sql"]) == ["sql"]
    assert lab.all_topics(["python"], []) == ["python"]


def test_make_record():
    assert lab.make_record() == ("Python", 6)


def _records():
    return [
        {"title": "A", "category": "основное", "amount": 4},
        {"title": "B", "category": "дополнительное", "amount": 2},
        {"title": "C", "category": "основное", "amount": 3},
    ]


def test_totals_by_category():
    assert lab.totals_by_category(_records()) == {
        "основное": 7, "дополнительное": 2
    }


def test_titles_in_category():
    records = _records()
    assert lab.titles_in_category(records, "основное") == ["A", "C"]
    assert lab.titles_in_category(records, "нет") == []


def test_totals_empty():
    assert lab.totals_by_category([]) == {}


def test_records_not_mutated():
    records = _records()
    snapshot = [record.copy() for record in records]
    lab.totals_by_category(records)
    lab.titles_in_category(records, "основное")
    assert records == snapshot


def test_summary_sorted_by_total():
    assert lab.summary_sorted_by_total(_records()) == [
        ("основное", 7), ("дополнительное", 2)
    ]