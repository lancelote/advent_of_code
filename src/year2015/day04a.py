"""2015 - Day 4 Part 1: The Ideal Stocking Stuffer."""

from hashlib import md5
from itertools import count


def solve(task: str) -> int:
    prefix_hash = md5(task.encode())

    for i in count():
        candidate = prefix_hash.copy()
        candidate.update(str(i).encode())
        digest = candidate.digest()

        if digest[0] == 0 and digest[1] == 0 and digest[2] < 16:
            return i

    raise AssertionError("unreachable")
