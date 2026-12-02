"""2026 - Day 2 Part 1: Fulminating Farmland"""

import pytest

from src.year2026.day02a import solve


@pytest.mark.parametrize(
    "task,expected",
    (
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ),
)
def test_solve(task, expected):
    assert solve(task) == expected
