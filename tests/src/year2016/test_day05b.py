"""2016 - Day 5 Part 2: How About a Nice Game of Chess tests."""

from src.year2016.day05b import solve


def test_solve(monkeypatch):
    candidates = [
        0,
        1,
        3231929,
        3231930,
        5357525,
        5708769,
        8036669,
        8605828,
        8609554,
        13666005,
        13753421,
        99999999,
    ]
    monkeypatch.setattr("src.year2016.day05b.count", lambda: iter(candidates))
    assert solve("abc") == "05ace8e3"
