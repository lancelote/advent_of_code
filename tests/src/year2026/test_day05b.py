"""2026 - Day 5 Part 2: Rhythmic Factory"""

import pytest

from src.year2026.day05b import solve


@pytest.mark.parametrize(
    "task,expected",
    (
        ("[9] [*9] [/2] [1->9] [oct] [bksp]", 35332647),
        ("[1]", 1234),
    ),
)
def test_solve(task, expected):
    assert solve(task) == expected
