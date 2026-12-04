"""2026 - Day 3 Part 2: Foggy Forest"""

from src.year2026.day03a import process_data


def solve(task: str) -> int:
    count = 0
    forest = process_data(task)

    n_rows = len(forest)
    n_cols = len(forest[0])

    for r in range(n_rows - 1):
        for c in range(n_cols - 1):
            if forest[r][c] == "#":
                for dr in range(n_rows):
                    for dc in range(1, n_cols):
                        nr1 = r - dr
                        nc1 = c + dc

                        nr2 = r - dr + dc
                        nc2 = c + dc + dr

                        nr3 = r + dc
                        nc3 = c + dr

                        if not all(0 <= nr < n_rows for nr in (nr1, nr2, nr3)):
                            continue

                        if not all(0 <= nc < n_cols for nc in (nc1, nc2, nc3)):
                            continue

                        if (
                            forest[nr1][nc1]
                            == forest[nr2][nc2]
                            == forest[nr3][nc3]
                            == "#"
                        ):
                            count += 1

    return count
