from pathlib import Path


def read_matrix(path):
    path = Path(path)

    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise
    except UnicodeDecodeError as exc:
        raise ValueError(f"Файл не является текстом UTF-8: {exc}") from exc

    lines = text.splitlines()

    if not lines:
        raise ValueError("Файл пуст: отсутствует заголовок")

    header = lines[0].split()
    if len(header) != 2:
        raise ValueError("Строка 1: ожидалось два числа — количество строк и столбцов")

    try:
        rows, cols = int(header[0]), int(header[1])
    except ValueError:
        raise ValueError("Строка 1: количество строк и столбцов должно быть целыми числами")

    if rows <= 0 or cols <= 0:
        raise ValueError("Строка 1: количество строк и столбцов должно быть больше нуля")

    if len(lines) - 1 != rows:
        raise ValueError(
            f"Ожидалось {rows} строк данных, получено {len(lines) - 1}"
        )

    matrix = []
    for index in range(rows):
        line_number = index + 2
        parts = lines[index + 1].split()
        if len(parts) != cols:
            raise ValueError(
                f"Строка {line_number}: ожидалось {cols} чисел, получено {len(parts)}"
            )
        row = []
        for part in parts:
            try:
                row.append(int(part))
            except ValueError:
                raise ValueError(
                    f"Строка {line_number}: '{part}' не является целым числом"
                )
        matrix.append(row)

    return matrix


def selected_sum(matrix):
    total = 0
    for row in matrix:
        for value in row:
            if value > 0:
                total += value
    return total