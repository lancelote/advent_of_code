"""2026 - Day 2 Part 1: Fulminating Farmland"""

VIEWPOINTS = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

MOD = 6


def solve(task: str) -> int:
    distance = 0

    for instruction in task.strip():
        current_pos = distance % MOD
        target_pos = VIEWPOINTS[instruction]

        if current_pos == target_pos:
            distance += MOD
        elif current_pos < target_pos:
            distance += target_pos - current_pos
        else:
            distance += MOD - (current_pos - target_pos)

    return distance
