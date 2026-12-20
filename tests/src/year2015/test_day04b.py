"""2015 - Day 4 Part 2: The Ideal Stocking Stuffer."""

from src.year2015.day04b import solve


def test_returns_correct_result(monkeypatch):
    candidates = [
        0,
        1,
        9962622,
        9962623,
        9962624,  # correct
        9962625,
    ]
    monkeypatch.setattr("src.year2015.day04b.count", lambda: iter(candidates))
    assert solve("yzbqklnj") == 9962624
