"""2026 - Day 4 Part 2: Perilous Pier"""

from src.year2026.day04a import min_instructions


def solve(task: str) -> int:
    barcode = "".join(x for x in task if x != "\n")
    return min_instructions(barcode)
