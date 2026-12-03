import sys
from collections.abc import Iterator
from pathlib import Path

type Point = tuple[int, int]


def iter_squares(grid: list[str]) -> Iterator[tuple[Point, int]]:
    """Returns the top left corner and the side length"""
    m, n = len(grid), len(grid[0])

    for i in range(m):
        for j in range(n):
            if grid[i][j] == "#":
                for k in range(1, min(m - i, n - j)):
                    if grid[i + k][j] == grid[i][j + k] == grid[i + k][j + k] == "#":
                        yield ((i, j), k)


def find_bottom_corners(u: Point, v: Point) -> tuple[Point, Point]:
    """Given the top corners of a square, find the bottom ones"""
    dx, dy = v[0] - u[0], v[1] - u[1]
    w = (v[0] - dy, v[1] + dx)
    z = (w[0] - dx, w[1] - dy)
    return (w, z)


def iter_rotated_squares(
    grid: list[str],
) -> Iterator[tuple[Point, Point, Point, Point]]:
    """Returns the four corners of the square"""
    m, n = len(grid), len(grid[0])

    def in_bounds(v: Point) -> bool:
        return 0 <= v[0] < m and 0 <= v[1] < n

    def is_tree(v: Point) -> bool:
        return grid[v[0]][v[1]] == "#"

    for i in range(m):
        for j in range(n):
            if is_tree((i, j)):
                for ii in range(i, m):
                    for jj in range(j + 1, n):
                        if is_tree((ii, jj)):
                            w, z = find_bottom_corners((i, j), (ii, jj))
                            if (
                                in_bounds(w)
                                and in_bounds(z)
                                and is_tree(w)
                                and is_tree(z)
                            ):
                                yield (i, j), (ii, jj), w, z


def main() -> None:
    file_path = sys.argv[1]
    contents = Path(file_path).read_text()

    grid = contents.splitlines()

    part_1 = sum(1 for _ in iter_squares(grid))
    print(f"Part 1: {part_1}")

    part_2 = sum(1 for _ in iter_rotated_squares(grid))
    print(f"Part 2: {part_2}")


if __name__ == "__main__":
    main()
