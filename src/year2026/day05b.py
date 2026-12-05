"""2026 - Day 5 Part 2: Rhythmic Factory"""

from src.year2026.day05a import Button
from src.year2026.day05a import process_data


def get_permutation_nums(buttons: list[Button]) -> set[int]:
    nums_seen = set[int]()
    display_values: list[int] = [0]

    while display_values:
        display = display_values.pop()

        if display in nums_seen:
            continue

        if display > 9999:
            continue

        nums_seen.add(display)

        for button in buttons:
            display_values.append(button.apply_to(display))

    return nums_seen


def solve(task: str) -> int:
    buttons = process_data(task)
    return sum(get_permutation_nums(buttons))
