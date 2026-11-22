import table


def test_row_sums():
    assert table.row_sums([[1, 2, 3], [4, 5, 6]]) == [6, 15]


def test_column_sums():
    assert table.column_sums([[1, 2, 3], [4, 5, 6]]) == [5, 7, 9]


def test_single_cell():
    assert table.row_sums([[7]]) == [7]
    assert table.column_sums([[7]]) == [7]


def test_column_vector():
    assert table.row_sums([[1], [-1], [0]]) == [1, -1, 0]
    assert table.column_sums([[1], [-1], [0]]) == [0]


def test_empty_matrix():
    assert table.row_sums([]) == []
    assert table.column_sums([]) == []
    assert table.transform([]) == []


def test_diagonal_pattern_size_1():
    assert table.diagonal_pattern(1) == [[0]]


def test_diagonal_pattern_size_3():
    assert table.diagonal_pattern(3) == [
        [0, 1, 1],
        [2, 0, 1],
        [2, 2, 0],
    ]


def test_transform_variant_1():
    control = [[-2, 0, 3], [4, -5, 6]]
    assert table.transform(control) == [[0, 0, 3], [4, 0, 6]]


def test_transform_independent():
    control = [[-2, 0, 3], [4, -5, 6]]
    result = table.transform(control)
    result[0][0] = 999
    assert control[0][0] == -2


def test_transform_does_not_mutate():
    control = [[-2, 0, 3], [4, -5, 6]]
    snapshot = [row.copy() for row in control]
    table.transform(control)
    assert control == snapshot