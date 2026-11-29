import json
from pathlib import Path

from analysis import (
    read_todos,
    completion_counts,
    top_users,
    leader_task_ids,
    select_tasks,
)

BASE = Path(__file__).resolve().parent
SOURCE = BASE / "todos.json"
LEADERS_FILE = BASE / "leaders.json"
SELECTED_FILE = BASE / "selected.json"


def read_positive_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: это не целое число. Попробуйте снова.")
            continue
        if value <= 0:
            print("Ошибка: число должно быть больше нуля. Попробуйте снова.")
            continue
        return value


def write_json(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def main():
    try:
        todos = read_todos(SOURCE)
    except FileNotFoundError:
        print(f"Ошибка: файл {SOURCE.name} не найден.")
        return
    except json.JSONDecodeError as exc:
        print(f"Ошибка JSON: {exc}")
        return
    except UnicodeError as exc:
        print(f"Ошибка кодировки: {exc}")
        return
    except ValueError as exc:
        print(f"Ошибка структуры данных: {exc}")
        return
    except OSError as exc:
        print(f"Ошибка доступа к файлу: {exc}")
        return

    counts = completion_counts(todos)
    leaders = top_users(counts)
    leader_ids = leader_task_ids(todos, leaders)

    user_id = read_positive_int("Введите user_id: ")
    selected = select_tasks(todos, user_id)  # вариант 1: parameter не нужен
    selected_ids = [item["id"] for item in selected]

    print("Количества завершённых задач:", counts)
    print("Лидеры:", leaders)
    print("Задачи лидеров:", leader_ids)
    print(f"Задачи пользователя {user_id}: {selected_ids}")

    try:
        write_json(LEADERS_FILE, leader_ids)
        write_json(SELECTED_FILE, selected)
    except OSError as exc:
        print(f"Не удалось сохранить результаты: {exc}")
        return

    print(f"Сохранено: {LEADERS_FILE.name}, {SELECTED_FILE.name}")


if __name__ == "__main__":
    main()