"""2016 - Day 5 Part 2: How About a Nice Game of Chess."""

import hashlib
from itertools import count


def solve(task: str) -> str:
    """Find the secret door password."""
    password = [""] * 8
    to_fill = set(range(8))

    prefix = hashlib.md5(task.encode())

    for i in count():
        candidate = prefix.copy()
        candidate.update(str(i).encode())
        digest = candidate.digest()

        if digest[0] == 0 and digest[1] == 0 and digest[2] < 16:
            hex_value = digest.hex()

            if "0" <= hex_value[5] < "9":
                idx = int(hex_value[5])
                value = hex_value[6]

                if idx in to_fill:
                    password[idx] = value
                    to_fill.remove(idx)

                    if not to_fill:
                        break

    return "".join(password)
