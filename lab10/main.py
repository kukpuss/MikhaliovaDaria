from pathlib import Path

from files_lab import read_matrix, selected_sum
from table import row_sums, column_sums

BASE = Path(__file__).resolve().parent
SOURCE = BASE / "matrix.txt"
REPORT = BASE / "report.txt"


def read_positive_integer():
    while True:
        raw = input("Введите положительное целое: ").strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: это не целое число. Попробуйте снова.")
            continue
        if value <= 0:
            print("Ошибка: число должно быть больше нуля. Попробуйте снова.")
            continue
        return value


def main():
    try:
        matrix = read_matrix(SOURCE)
    except FileNotFoundError:
        print(f"Ошибка: файл {SOURCE.name} не найден.")
        return
    except ValueError as exc:
        print(f"Ошибка формата: {exc}")
        return
    except OSError as exc:
        print(f"Ошибка доступа к файлу: {exc}")
        return

    rows = row_sums(matrix)
    cols = column_sums(matrix)
    variant = selected_sum(matrix)

    lines = [
        "Суммы строк: " + " ".join(str(x) for x in rows),
        "Суммы столбцов: " + " ".join(str(x) for x in cols),
        f"Результат варианта: {variant}",
    ]
    content = "\n".join(lines) + "\n"

    try:
        REPORT.write_text(content, encoding="utf-8")
    except OSError as exc:
        print(f"Не удалось записать отчёт: {exc}")
        return

    print(f"Отчёт сохранён: {REPORT.name}")


if __name__ == "__main__":
    main()