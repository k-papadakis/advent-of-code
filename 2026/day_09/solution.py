import sys
from pathlib import Path
from typing import Literal

type Pipe = Literal["|", "-", "L", "F", "7", "J"]
type Grid = list[list[Literal[".", "#"] | Pipe]]
type Vec = tuple[int, int]


UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)

DIRS = [UP, DOWN, LEFT, RIGHT]

PIPE2NBRS: dict[Pipe, frozenset[Vec]] = {
    "|": frozenset({UP, DOWN}),
    "-": frozenset({LEFT, RIGHT}),
    "F": frozenset({DOWN, RIGHT}),
    "7": frozenset({LEFT, DOWN}),
    "L": frozenset({UP, RIGHT}),
    "J": frozenset({LEFT, UP}),
}
NBRS2PIPE: dict[frozenset[Vec], Pipe] = {v: k for k, v in PIPE2NBRS.items()}

TTP: dict[Pipe, int] = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def maybe_resolve_pipe(grid: Grid, p: Vec) -> Pipe | None:
    m, n = len(grid), len(grid[0])

    pool: set[Vec] = set(DIRS)
    req: set[Vec] = set()
    for dx, dy in DIRS:
        x, y = p[0] + dx, p[1] + dy
        if 0 <= x < m and 0 <= y < n:
            match grid[x][y]:
                case "#":
                    pool.remove((dx, dy))
                case ".":
                    continue
                case pipe:
                    if (-dx, -dy) in PIPE2NBRS[pipe]:
                        req.add((dx, dy))
                    else:
                        pool.remove((dx, dy))
        else:
            pool.remove((dx, dy))

    match len(pool), len(req):
        case 2, _:
            return NBRS2PIPE[frozenset(pool)]
        case _, 2:
            return NBRS2PIPE[frozenset(req)]
        case _:
            return None


def step(grid: Grid) -> bool:
    m, n = len(grid), len(grid[0])
    changed = False
    for i in range(m):
        for j in range(n):
            if grid[i][j] == ".":
                pipe = maybe_resolve_pipe(grid, (i, j))
                if pipe is not None:
                    grid[i][j] = pipe
                    changed = True
    return changed


def time_to_print_grid(grid: Grid) -> int:
    m, n = len(grid), len(grid[0])
    return sum(
        (1 + i + j * 1000) * TTP[pipe]
        for i in range(m)
        for j in range(n)
        if (pipe := grid[i][j]) in TTP
    )


def grid2str(grid: Grid) -> str:
    return "\n".join("".join(row) for row in grid)


def main() -> None:
    file_path = sys.argv[1]
    contents = Path(file_path).read_text()

    grid: Grid = list(map(list, contents.strip().splitlines()))  # pyright: ignore[reportAssignmentType]

    while step(grid):
        continue

    part_1 = time_to_print_grid(grid)
    print(f"Part 1: {part_1}")


if __name__ == "__main__":
    main()
