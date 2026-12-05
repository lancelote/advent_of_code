"""2026 - Day 5 Part 1: Rhythmic Factory"""

from src.year2026.day05a import solve


def test_solve():
    assert solve("[9] [*9] [/2] [1->9] [oct] [bksp]") == 4268
