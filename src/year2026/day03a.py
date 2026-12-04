"""2026 - Day 3 Part 1: Foggy Forest"""


def process_data(task: str) -> list[list[str]]:
    return [list(line) for line in task.splitlines()]


def solve(task: str) -> int:
    count = 0
    forest = process_data(task)

    n_rows = len(forest)
    n_cols = len(forest[0])

    for r in range(n_rows - 1):
        for c in range(n_cols - 1):
            if forest[r][c] == "#":
                for d in range(1, min(n_rows - r, n_cols - c)):
                    if (
                        forest[r][c + d] == "#"
                        and forest[r + d][c] == "#"
                        and forest[r + d][c + d] == "#"
                    ):
                        count += 1

    return count
