"""2015 - Day 11 Part 1: Corporate Policy."""

from src.year2015.day11b import Number
from src.year2015.day11b import solve


def test_increment_skip_banned():
    num = Number.from_line("aahzzzzz")
    num.incr()
    assert str(num) == "aajaaaaa"


def test_solve():
    assert solve("hepxcrrq") == "heqaabcc"
