def validate_records(records):
    if not isinstance(records, list):
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()
    for index, item in enumerate(records):
        where = f"Запись #{index + 1}"

        if not isinstance(item, dict):
            raise ValueError(f"{where}: ожидался объект")

        for key in ("id", "title", "category", "amount", "completed"):
            if key not in item:
                raise ValueError(f"{where}: отсутствует поле '{key}'")

        if type(item["id"]) is not int or item["id"] <= 0:
            raise ValueError(f"{where}: id должен быть положительным целым")
        if item["id"] in seen_ids:
            raise ValueError(f"{where}: id={item['id']} повторяется")
        seen_ids.add(item["id"])

        for key in ("title", "category"):
            if not isinstance(item[key], str) or not item[key].strip():
                raise ValueError(f"{where}: {key} должен быть непустой строкой")

        if type(item["amount"]) is not int or item["amount"] < 0:
            raise ValueError(f"{where}: amount должен быть целым >= 0")

        if type(item["completed"]) is not bool:
            raise ValueError(f"{where}: completed должен быть bool")


def next_id(records):
    return max((item["id"] for item in records), default=0) + 1


def add_record(records, title, category, amount):
    title = title.strip()
    category = category.strip()
    if not title:
        raise ValueError("Название не должно быть пустым")
    if not category:
        raise ValueError("Категория не должна быть пустой")
    if type(amount) is not int or amount < 0:
        raise ValueError("Количество должно быть целым >= 0")

    record = {
        "id": next_id(records),
        "title": title,
        "category": category,
        "amount": amount,
        "completed": False,
    }
    records.append(record)
    return record


def find_records(records, query):
    query = query.strip()
    if not query:
        raise ValueError("Поисковый запрос не должен быть пустым")
    needle = query.lower()
    return [item for item in records if needle in item["title"].lower()]


def set_completed(records, record_id, completed):
    if type(completed) is not bool:
        raise ValueError("completed должен быть bool")
    for item in records:
        if item["id"] == record_id:
            item["completed"] = completed
            return True
    return False


def delete_record(records, record_id):
    for index, item in enumerate(records):
        if item["id"] == record_id:
            del records[index]
            return True
    return False


def statistics(records):
    completed = sum(1 for item in records if item["completed"])
    by_category = {}
    for item in records:
        key = item["category"].strip()
        by_category[key] = by_category.get(key, 0) + item["amount"]

    return {
        "total": len(records),
        "completed": completed,
        "not_completed": len(records) - completed,
        "amount_total": sum(item["amount"] for item in records),
        "by_category": dict(sorted(by_category.items())),
    }


def sorted_by_id(records):
    return sorted(records, key=lambda item: item["id"])