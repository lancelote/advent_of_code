"""2026 - Day 1 Part 1: Dusty Shed"""


def process_data(data: str) -> list[int]:
    return [int(line) for line in data.splitlines()]


def count_ids(ids: list[int]) -> dict[int, int]:
    result: dict[int, int] = {}

    for x in ids:
        result[x] = result.get(x, 0) + 1

    return result


def get_top(num: int, counts: dict[int, int]) -> list[int]:
    sorted_ids = sorted([(v, k) for k, v in counts.items()], reverse=True)
    return [k for _, k in sorted_ids[:num]]


def solve(task: str) -> int:
    ids = process_data(task)
    id_to_count = count_ids(ids)
    a, b, c = get_top(3, id_to_count)

    return a * b * c
