import json


def validate_todos(data):
    if not isinstance(data, list):
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()
    for index, item in enumerate(data):
        where = f"Запись #{index + 1}"

        if not isinstance(item, dict):
            raise ValueError(f"{where}: ожидался объект (словарь)")

        for key in ("id", "userId", "title", "completed"):
            if key not in item:
                raise ValueError(f"{where}: отсутствует поле '{key}'")

        if type(item["id"]) is not int or item["id"] <= 0:
            raise ValueError(f"{where}: id должен быть положительным целым")
        if type(item["userId"]) is not int or item["userId"] <= 0:
            raise ValueError(f"{where}: userId должен быть положительным целым")

        if not isinstance(item["title"], str) or not item["title"].strip():
            raise ValueError(f"{where}: title должен быть непустой строкой")

        if type(item["completed"]) is not bool:
            raise ValueError(f"{where}: completed должен быть логическим значением")

        if item["id"] in seen_ids:
            raise ValueError(f"{where}: id={item['id']} повторяется")
        seen_ids.add(item["id"])


def completion_counts(todos):
    counts = {}
    for item in todos:
        user = item["userId"]
        counts.setdefault(user, 0)
        if item["completed"]:
            counts[user] += 1
    return counts


def top_users(counts):
    if not counts:
        return []
    best = max(counts.values())
    if best == 0:
        return []
    return sorted(user for user, value in counts.items() if value == best)


def leader_task_ids(todos, leaders):
    leaders_set = set(leaders)
    return [
        item["id"]
        for item in todos
        if item["completed"] and item["userId"] in leaders_set
    ]


def select_tasks(todos, user_id, parameter=None):
    return [item for item in todos if item["userId"] == user_id]


def read_todos(path):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
    validate_todos(data)
    return data