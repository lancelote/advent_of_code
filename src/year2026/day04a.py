"""2026 - Day 4 Part 1: Perilous Pier"""


def min_instructions(barcode: str) -> int:
    n = len(barcode)

    for window_size in range(1, n):
        model = list(barcode[:window_size])

        for i in range(window_size, n):
            expected = model[i % window_size]
            actual = barcode[i]

            if actual == expected:
                continue

            if expected == "?":
                model[i % window_size] = actual
                continue

            if actual == "?":
                continue

            break
        else:
            return window_size

    return n


def solve(task: str) -> int:
    barcodes = task.strip().splitlines()
    return sum(min_instructions(barcode) for barcode in barcodes)
