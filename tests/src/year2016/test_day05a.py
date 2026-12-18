"""2016 - Day 5 Part 2: How About a Nice Game of Chess."""

from src.year2016.day05a import solve


def test_solve(monkeypatch):
    candidates = [
        0,
        34211,
        3231929,
        5017308,
        5278568,
        5357525,
        5708769,
        6082117,
        8036669,
        8605828,
    ]
    monkeypatch.setattr("src.year2016.day05a.count", lambda: iter(candidates))
    assert solve("abc") == "18f47a30"
