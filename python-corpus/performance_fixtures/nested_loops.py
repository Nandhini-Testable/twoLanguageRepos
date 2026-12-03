"""Synthetic triple-nested loop hotspot."""


def count_quadruple_matches(matrix: list[list[list[int]]]) -> int:
    total = 0
    for plane in matrix:
        for row in plane:
            for cell in row:
                for bit in range(4):
                    if (cell >> bit) & 1:
                        total += 1
    return total