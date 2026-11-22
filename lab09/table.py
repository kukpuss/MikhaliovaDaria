def row_sums(matrix):
    return [sum(row) for row in matrix]


def column_sums(matrix):
    if not matrix:
        return []
    columns = len(matrix[0])
    return [sum(matrix[row][col] for row in range(len(matrix)))
            for col in range(columns)]


def diagonal_pattern(size):
    return [[0 if row == column else 1 if row < column else 2
             for column in range(size)]
            for row in range(size)]


def transform(matrix):
    return [[0 if value < 0 else value for value in row]
            for row in matrix]


if __name__ == "__main__":
    control = [[-2, 0, 3], [4, -5, 6]]
    print("Строки:", row_sums(control))
    print("Столбцы:", column_sums(control))
    print("Узор 3:")
    for row in diagonal_pattern(3):
        print(*row)
    print("Преобразование:", transform(control))