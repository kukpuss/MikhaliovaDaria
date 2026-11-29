import json
from pathlib import Path

from logic import (
    add_record,
    delete_record,
    find_records,
    set_completed,
    sorted_by_id,
    statistics,
)
from storage import load_records, save_records

BASE = Path(__file__).resolve().parent
DATA = BASE / "data.json"
UNIT = "ч."



def read_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Значение не должно быть пустым. Повторите ввод.")


def read_nonnegative_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: нужно целое число. Повторите ввод.")
            continue
        if value < 0:
            print("Ошибка: число должно быть >= 0. Повторите ввод.")
            continue
        return value


def read_positive_int(prompt):
    while True:
        value = read_nonnegative_int(prompt)
        if value > 0:
            return value
        print("Ошибка: ID должен быть положительным. Повторите ввод.")


def read_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("да", "д", "yes", "y"):
            return True
        if answer in ("нет", "н", "no", "n"):
            return False
        print("Ответьте «да» или «нет».")



def format_record(item):
    status = "выполнено" if item["completed"] else "не выполнено"
    return (
        f"[{item['id']}] {item['title']} | {item['category']} | "
        f"{item['amount']} {UNIT} | {status}"
    )


def show_records(records):
    if not records:
        print("Нет записей.")
        return
    for item in sorted_by_id(records):
        print(format_record(item))


def show_statistics(records):
    stats = statistics(records)
    print(f"Всего записей: {stats['total']}")
    print(f"Выполнено: {stats['completed']}")
    print(f"Не выполнено: {stats['not_completed']}")
    print(f"Сумма часов: {stats['amount_total']}")
    if stats["by_category"]:
        print("По категориям:")
        for category, total in stats["by_category"].items():
            print(f"  {category}: {total}")
    else:
        print("По категориям: нет данных")



def cmd_show(records):
    show_records(records)


def cmd_add(records):
    title = read_nonempty("Название: ")
    category = read_nonempty("Категория: ")
    amount = read_nonnegative_int("Количество часов: ")
    record = add_record(records, title, category, amount)
    print(f"Добавлена запись ID {record['id']}.")


def cmd_find(records):
    query = read_nonempty("Подстрока названия: ")
    found = find_records(records, query)
    if not found:
        print("Ничего не найдено.")
    else:
        for item in sorted_by_id(found):
            print(format_record(item))


def cmd_set_status(records):
    record_id = read_positive_int("ID записи: ")
    print("1 — выполнено, 0 — не выполнено")
    while True:
        raw = input("Новый статус: ").strip()
        if raw in ("1", "0"):
            completed = raw == "1"
            break
        print("Введите 1 или 0.")
    if set_completed(records, record_id, completed):
        print("Статус обновлён.")
    else:
        print(f"Запись с ID {record_id} не найдена.")


def cmd_delete(records):
    record_id = read_positive_int("ID для удаления: ")
    if not read_yes_no(f"Удалить запись {record_id}? (да/нет): "):
        print("Удаление отменено.")
        return
    if delete_record(records, record_id):
        print("Запись удалена.")
    else:
        print(f"Запись с ID {record_id} не найдена.")


def cmd_save(records):
    try:
        save_records(DATA, records)
    except OSError as exc:
        print(f"Ошибка сохранения: {exc}")
        return False
    print(f"Сохранено в {DATA.name}.")
    return True


MENU = """
1. Показать записи
2. Добавить запись
3. Найти записи
4. Изменить статус
5. Удалить запись
6. Показать статистику
7. Сохранить данные
0. Выйти
"""


def main():
    if DATA.exists():
        try:
            records = load_records(DATA)
        except json.JSONDecodeError as exc:
            print(f"Ошибка JSON: {exc}. Запуск прекращён, файл не изменён.")
            return
        except UnicodeError as exc:
            print(f"Ошибка кодировки: {exc}. Запуск прекращён, файл не изменён.")
            return
        except ValueError as exc:
            print(f"Ошибка структуры данных: {exc}. Запуск прекращён, файл не изменён.")
            return
        except OSError as exc:
            print(f"Ошибка доступа: {exc}. Запуск прекращён.")
            return
        print(f"Загружено записей: {len(records)}.")
    else:
        records = []
        print("Файл data.json не найден. Начат пустой список.")

    handlers = {
        "1": cmd_show,
        "2": cmd_add,
        "3": cmd_find,
        "4": cmd_set_status,
        "5": cmd_delete,
        "6": lambda rec: show_statistics(rec),
        "7": cmd_save,
    }

    while True:
        print(MENU)
        command = input("Выберите пункт: ").strip()

        if command == "0":
            if read_yes_no("Сохранить изменения перед выходом? (да/нет): "):
                if not cmd_save(records):
                    continue  # ошибка записи — остаёмся в меню
            print("Выход.")
            return

        handler = handlers.get(command)
        if handler is None:
            print("Неизвестная команда. Повторите ввод.")
            continue
        handler(records)


if __name__ == "__main__":
    main()