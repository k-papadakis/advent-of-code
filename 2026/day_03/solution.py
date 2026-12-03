import sys
from collections.abc import Iterator
from pathlib import Path


def iter_squares(grid: list[str]) -> Iterator[tuple[int, int, int, int]]:
    m, n = len(grid), len(grid[0])

    for i in range(m):
        for j in range(n):
            if grid[i][j] == "#":
                for k in range(1, min(m - i, n - j)):
                    if grid[i + k][j] == grid[i][j + k] == grid[i + k][j + k] == "#":
                        yield (i, j, i + k, j + k)


def main() -> None:
    file_path = sys.argv[1]
    contents = Path(file_path).read_text()

    grid = contents.splitlines()

    part_1 = sum(1 for _ in iter_squares(grid))
    print(f"Part 1: {part_1}")


if __name__ == "__main__":
    main()
