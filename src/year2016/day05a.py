"""2016 - Day 5 Part 1: How About a Nice Game of Chess."""

import hashlib
from itertools import count


def solve(task: str) -> str:
    """Find the secret door password."""
    password = ""

    prefix = hashlib.md5(task.encode())

    for i in count():
        candidate = prefix.copy()
        candidate.update(str(i).encode())
        digest = candidate.digest()

        if digest[0] == 0 and digest[1] == 0 and digest[2] < 16:
            password += digest.hex()[5]
            if len(password) == 8:
                return password

    raise AssertionError("unreachable")
