import table


def read_matrix():
    rows = int(input("Количество строк: "))
    columns = int(input("Количество столбцов: "))
    matrix = []
    for _ in range(rows):
        row = [int(part) for part in input("Строка таблицы: ").split()]
        while len(row) != columns:
            print(f"Нужно ровно {columns} чисел")
            row = [int(part) for part in input("Повторите строку: ").split()]
        matrix.append(row)
    return matrix


def print_matrix(matrix):
    for row in matrix:
        print(*row)


def main():
    matrix = read_matrix()

    print("\nИсходная таблица:")
    print_matrix(matrix)

    print("\nСуммы строк:", table.row_sums(matrix))
    print("Суммы столбцов:", table.column_sums(matrix))

    size = int(input("\nПоложительный размер узора: "))
    while size < 1:
        size = int(input("Размер должен быть >= 1: "))
    print("Диагональный узор:")
    print_matrix(table.diagonal_pattern(size))

    transformed = table.transform(matrix)
    print("\nПреобразованная таблица (отрицательные → 0):")
    print_matrix(transformed)
    if transformed:
        transformed[0][0] = 999
        print("\nПосле изменения result[0][0]:")
        print("Исходная[0][0] =", matrix[0][0])
        print("Результат[0][0] =", transformed[0][0])


if __name__ == "__main__":
    main()