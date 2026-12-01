"""2026 - Day 1 Part 1: Dusty Shed"""

from textwrap import dedent

from src.year2026.day01a import solve


def test_solve():
    task = dedent(
        """
        57
        57
        55
        57
        76
        78
        57
        45
        43
        78
        43
        76
        43
        78
        57
        45
        57
        76
        43
        43
        76
        """
    ).strip()
    assert solve(task) == 186276
