"""2015 - Day 11 Part 1: Corporate Policy."""

import pytest

from src.year2015.day11b import Number
from src.year2015.day11b import solve


@pytest.mark.parametrize(
    "line,expected",
    (
        ("aahzzzzz", "aajaaaaa"),
        ("heqaabcb", "heqaabcc"),
    ),
)
def test_increment(line, expected):
    num = Number.from_line(line)
    num.incr()
    assert str(num) == expected


@pytest.mark.parametrize(
    "task,expected",
    (
        ("ghijklmp", "ghjbbcdd"),
        ("hepxcrrq", "heqaabcc"),
    ),
)
def test_solve(task, expected):
    assert solve(task) == expected
