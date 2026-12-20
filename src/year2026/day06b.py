"""2026 - Day 6 Part 2: Obscured Airfield"""

from src.year2026.day06a import build_connections_dict
from src.year2026.day06a import get_random_corner

type Triangle = frozendict[int, tuple[int, int]]
type Matrix = list[list[int]]

DEFAULT_LIGHT_ID = 2026
DEFAULT_TRIANGLE: Triangle = frozendict({1: (47, 30), 2: (29, 59), 3: (56, 35)})


def triangulate(light: int, matrix: Matrix, triangle: Triangle) -> tuple[int, int]:
    y0, x0 = get_coordinates_by_id(light, matrix)
    y1, x1 = 0, 0

    a, b, c = triangle.keys()

    ay0, ax0 = get_coordinates_by_id(a, matrix)
    by0, bx0 = get_coordinates_by_id(b, matrix)
    cy0, cx0 = get_coordinates_by_id(c, matrix)

    ax1, ay1 = triangle[a]
    bx1, by1 = triangle[b]
    cx1, cy1 = triangle[c]

    order_x0 = [
        i for _, i in sorted([(ax0, 1), (bx0, 2), (cx0, 3)], key=lambda x: x[0])
    ]
    order_y0 = [
        i for _, i in sorted([(ay0, 1), (by0, 2), (cy0, 3)], key=lambda x: x[0])
    ]

    order_x1 = [
        i for _, i in sorted([(ax1, 1), (bx1, 2), (cx1, 3)], key=lambda x: x[0])
    ]
    order_y1 = [
        i for _, i in sorted([(ay1, 1), (by1, 2), (cy1, 3)], key=lambda x: x[0])
    ]

    if order_x0 == order_x1:
        x1 = ax1 - (ax0 - x0)
    elif order_x0 == order_x1[::-1]:
        x1 = ax1 + (ax0 - x0)
    elif order_x0 == order_y1:
        y1 = ay1 - (ax0 - x0)
    elif order_x0 == order_y1[::-1]:
        y1 = ay1 + (ax0 - x0)
    else:
        raise ValueError("no matching axis for X0")

    if order_y0 == order_y1:
        y1 = ay1 - (ay0 - y0)
    elif order_y0 == order_y1[::-1]:
        y1 = ay1 + (ay0 - y0)
    elif order_y0 == order_x1:
        x1 = ax1 - (ay0 - y0)
    elif order_y0 == order_x1[::-1]:
        x1 = ax1 - (ay0 - y0)
    else:
        raise ValueError("no matching axis for Y0")

    return x1, y1


def reconstruct_matrix(
    connections: dict[int, set[int]],
) -> Matrix:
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
    for r, row in enumerate(matrix):
        for c, light in enumerate(row):
            if light == light_id:
                return r, c
    raise ValueError("cannot find the light")


def solve(
    task: str,
    light_id: int = DEFAULT_LIGHT_ID,
    triangle: Triangle = DEFAULT_TRIANGLE,
) -> int:
    connections = build_connections_dict(task)
    matrix = reconstruct_matrix(connections)
    x, y = triangulate(light_id, matrix, triangle)
    return x * 100 + y
