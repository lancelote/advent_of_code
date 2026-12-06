"""2026 - Day 6 Part 1: Obscured Airfield"""

from textwrap import dedent

from src.year2026.day06a import solve


def test_solve():
    task = dedent("""
        7-8
        6-9,8
        1-4,6
        5-7,6,2
        9-2,4
        3-1
        8-3
    """).strip()
    assert solve(task) == 6
