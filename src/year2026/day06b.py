"""2026 - Day 6 Part 2: Obscured Airfield"""

from src.year2026.day06a import build_connections_dict
from src.year2026.day06a import get_random_corner

type Triangle = frozendict[int, tuple[int, int]]
type Matrix = list[list[int]]

DEFAULT_LIGHT_ID = 2026
DEFAULT_TRIANGLE: Triangle = frozendict({1: (47, 30), 2: (29, 59), 3: (56, 35)})


def triangulate(light: int, matrix: Matrix, triangle: Triangle) -> tuple[int, int]:
    a, _, _ = triangle.keys()

    ax0, ay0 = get_coordinates_by_id(a, matrix)
    ax1, ay1 = triangle[a]

    x0, y0 = get_coordinates_by_id(light, matrix)

    return x0 - ax0 + ax1, y0 - ay0 + ay1


def reconstruct_matrix(connections: dict[int, set[int]]) -> Matrix:
    def is_corner(light: int) -> bool:
        return len(connections[light]) == 2

    def is_edge(light: int) -> bool:
        return is_corner(light) or len(connections[light]) == 3

    matrix: Matrix = []
    corner = get_random_corner(connections)
    seen = {corner}

    # re-construct first row - pick orientation randomly
    row = [corner]
    _, b = connections[corner]

    while not is_corner(b):
        row.append(b)
        seen.add(b)

        test_a, test_b = connections[b] - seen

        if is_edge(test_a):
            b = test_a
        elif is_edge(test_b):
            b = test_b
        else:
            raise ValueError("edge light not found")

    row.append(b)
    seen.add(b)

    matrix.append(row)

    # re-construct other rows
    n = len(row)
    for _ in range(1, n):
        row: list[int] = []

        for light_above in matrix[-1]:
            a = (connections[light_above] - seen).pop()
            row.append(a)
            seen.add(a)

        matrix.append(row)

    return matrix


def get_coordinates_by_id(light_id: int, matrix: Matrix) -> tuple[int, int]:
    n_rows = len(matrix)

    for r, row in enumerate(matrix):
        for c, light in enumerate(row):
            if light == light_id:
                return c, n_rows - r - 1

    raise ValueError("cannot find the light")


def is_transpose_needed(matrix: Matrix, triangle: Triangle) -> bool:
    a, b, c = triangle.keys()

    ax0, ay0 = get_coordinates_by_id(a, matrix)
    bx0, by0 = get_coordinates_by_id(b, matrix)
    cx0, cy0 = get_coordinates_by_id(c, matrix)

    ax1, ay1 = triangle[a]
    bx1, by1 = triangle[b]
    cx1, cy1 = triangle[c]

    return (
        ax0 - bx0 == by1 - ay1
        and ax0 - cx0 == cy1 - ay1
        and bx0 - cx0 == cy1 - by1
        and ay0 - by0 == bx1 - ax1
        and ay0 - cy0 == cx1 - ax1
        and by0 - cy0 == cx1 - bx1
    )


def is_correctly_positioned(matrix: Matrix, triangle: Triangle) -> bool:
    a, b, c = triangle.keys()

    ax0, ay0 = get_coordinates_by_id(a, matrix)
    bx0, by0 = get_coordinates_by_id(b, matrix)
    cx0, cy0 = get_coordinates_by_id(c, matrix)

    ax1, ay1 = triangle[a]
    bx1, by1 = triangle[b]
    cx1, cy1 = triangle[c]

    return (
        ax0 - bx0 == ax1 - bx1
        and ax0 - cx0 == ax1 - cx1
        and bx0 - cx0 == bx1 - cx1
        and ay0 - by0 == ay1 - by1
        and ay0 - cy0 == ay1 - cy1
        and by0 - cy0 == by1 - cy1
    )


def transpose(matrix: Matrix) -> Matrix:
    n_rows = len(matrix)
    n_cols = len(matrix[0])

    new_matrix: Matrix = []

    for c in range(n_cols):
        new_row: list[int] = []

        for r in range(n_rows):
            new_row.append(matrix[r][c])

        new_matrix.append(new_row)

    return new_matrix


def rotate(matrix: Matrix) -> Matrix:
    n_rows = len(matrix)
    n_cols = len(matrix[0])

    new_matrix: Matrix = [[0] * n_rows for _ in range(n_cols)]

    for r in range(n_rows):
        for c in range(n_cols):
            x = matrix[r][c]
            new_matrix[c][n_rows - r - 1] = x

    return new_matrix


def solve(
    task: str,
    light_id: int = DEFAULT_LIGHT_ID,
    triangle: Triangle = DEFAULT_TRIANGLE,
) -> int:
    connections = build_connections_dict(task)
    matrix = reconstruct_matrix(connections)

    for _ in range(4):
        if is_correctly_positioned(matrix, triangle):
            break

        if is_transpose_needed(matrix, triangle):
            matrix = transpose(matrix)
        else:
            matrix = rotate(matrix)

    if not is_correctly_positioned(matrix, triangle):
        raise ValueError("cannot correctly position the matrix")

    x, y = triangulate(light_id, matrix, triangle)
    return x * 100 + y
