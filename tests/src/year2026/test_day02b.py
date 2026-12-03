"""2026 - Day 2 Part 2: Fulminating Farmland"""

import pytest

from src.year2026.day02b import solve


@pytest.mark.parametrize(
    "task,expected",
    (("roygbvroygbvroygbv", 103),),
)
def test_solve(task, expected):
    assert solve(task) == expected
