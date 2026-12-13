"""2026 - Day 6 Part 2: Obscured Airfield"""

from textwrap import dedent

from src.year2026.day06b import Triangle
from src.year2026.day06b import solve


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
    triangle: Triangle = frozendict({1: (11, 20), 2: (10, 22), 3: (12, 20)})
    assert solve(task, light_id=7, triangle=triangle) == 1222
