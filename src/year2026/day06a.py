"""2026 - Day 6 Part 1: Obscured Airfield"""

from collections import defaultdict


def build_connections_dict(task: str) -> dict[int, set[int]]:
    connections: dict[int, set[int]] = defaultdict(set)

    for line in task.strip().splitlines():
        start_part, end_part = line.split("-")
        start = int(start_part)

        for end_subpart in end_part.split(","):
            end = int(end_subpart)

            connections[start].add(end)
            connections[end].add(start)

    return connections


def get_random_corner(connections: dict[int, set[int]]) -> int:
    for k, v in connections.items():
        if len(v) == 2:
            return k

    raise ValueError("angle not found")


def find_center(corner: int, connections: dict[int, set[int]]) -> int:
    diagonal_path = [corner]

    next_one = corner
    next_two = set[int]()

    while True:
        next_two = connections[next_one] - next_two
        if len(next_two) == 0:
            break

        a, b = next_two
        next_one = (connections[a] & connections[b] - {next_one}).pop()
        diagonal_path.append(next_one)

    n = len(diagonal_path)
    return diagonal_path[n // 2]


def solve(task: str) -> int:
    connections = build_connections_dict(task)
    corner = get_random_corner(connections)
    center = find_center(corner, connections)
    return center
