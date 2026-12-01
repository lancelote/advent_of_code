"""2026 - Day 1 Part 2: Dusty Shed"""

from year2026.day01a import count_ids
from year2026.day01a import process_data


def get_bottom(num: int, counts: dict[int, int]) -> list[int]:
    sorted_ids = sorted([(v, k) for k, v in counts.items()])
    return [k for _, k in sorted_ids[:num]]


def solve(task: str) -> int:
    ids = process_data(task)
    id_to_count = count_ids(ids)
    a, b, c = get_bottom(3, id_to_count)

    return a * b * c
