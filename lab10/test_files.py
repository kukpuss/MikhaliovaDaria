from pathlib import Path
from tempfile import TemporaryDirectory

from files_lab import read_matrix, selected_sum


def expect_value_error(text, fragment=None):
    with TemporaryDirectory() as directory:
        path = Path(directory) / "matrix.txt"
        path.write_text(text, encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError as exc:
            if fragment is not None:
                assert fragment in str(exc), f"Нет '{fragment}' в: {exc}"
            return
        else:
            assert False, "Ошибка не обнаружена"


with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(path) == [[7, -1]]

with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("1 1\n0\n", encoding="utf-8")
    assert read_matrix(path) == [[0]]

expect_value_error("")

expect_value_error("0 3\n")

expect_value_error("1 2\n1\n", fragment="Строка 2")

expect_value_error("1 2\n1 x\n", fragment="Строка 2")

expect_value_error("1 1\n1\n2\n")

with TemporaryDirectory() as directory:
    missing = Path(directory) / "nope.txt"
    try:
        read_matrix(missing)
    except FileNotFoundError:
        pass
    else:
        assert False, "Ожидалось FileNotFoundError"

assert selected_sum([[1, -2, 3], [4, 0, -6]]) == 8
assert selected_sum([[-1, -2]]) == 0

print("Все проверки пройдены")