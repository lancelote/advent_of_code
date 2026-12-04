"""2026 - Day 4 Part 1: Perilous Pier"""

from textwrap import dedent

import pytest

from src.year2026.day04a import min_instructions
from src.year2026.day04a import solve


@pytest.mark.parametrize(
    "barcode,expected",
    (
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
    ),
)
def test_min_instructions(barcode, expected):
    assert min_instructions(barcode) == expected


def test_solve():
    task = dedent("""
        rgbrgbrgbr
        ?rv
        o??v???y
        ??bg?v??
        ??b?????
        ???
    """).strip()

    assert solve(task) == 16
