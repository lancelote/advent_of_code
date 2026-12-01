"""2026 - Day 1 Part 2: Dusty Shed"""

from textwrap import dedent

from src.year2026.day01b import solve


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
    assert solve(task) == 193050
