import sys
from collections import defaultdict
from collections.abc import Generator
from enum import IntEnum
from itertools import combinations
from pathlib import Path

type Coord = tuple[int, int]
type Graph[T] = dict[T, set[T]]


def parse_contents(contents: str) -> Graph[int]:
    def parse_line(line: str) -> tuple[int, list[int]]:
        u_str, vs_str = line.split("-")
        vs = [int(x) for x in vs_str.split(",")]
        return int(u_str), vs

    graph: Graph[int] = defaultdict(set)
    for u, vs in map(parse_line, contents.splitlines()):
        for v in vs:
            graph[u].add(v)
            graph[v].add(u)

    return dict(graph)


class NodeType(IntEnum):
    Corner = 2
    Edge = 3
    Inner = 4


def node_type[T](graph: Graph[T], node: T) -> NodeType:
    return NodeType(len(graph[node]))


def find_midpoint[T](graph: Graph[T]) -> T:
    corners = [u for u in graph if node_type(graph, u) is NodeType.Corner]
    assert len(corners) == 4

    levels = [{c} for c in corners]
    visited = [set() for _ in range(4)]

    while not (intersection := set.intersection(*levels)):
        for i in range(4):
            next_level = {v for u in levels[i] for v in graph[u] if v not in visited[i]}
            levels[i] = next_level
            visited[i] |= next_level

    assert len(intersection) == 1
    return intersection.pop()


def traverse_edge[T](graph: Graph[T], origin: T, unit: T) -> Generator[T]:
    visited = {origin, unit}
    yield origin
    cur = unit
    while node_type(graph, cur) is not NodeType.Corner:
        yield cur
        edge_neighbors = [
            v for v in graph[cur] - visited if node_type(graph, v) is not NodeType.Inner
        ]
        assert len(edge_neighbors) == 1
        cur = edge_neighbors[0]
        visited.add(cur)
    yield cur


def coordinatize[T](graph: Graph[T], origin: T, unit: T) -> dict[T, Coord]:
    assert node_type(graph, origin) is NodeType.Corner
    assert node_type(graph, unit) is NodeType.Edge

    coords = {v: (0, j) for j, v in enumerate(traverse_edge(graph, origin, unit))}

    row = set(coords)
    while row:
        next_row = set()
        for u in row:
            match list(graph[u] - coords.keys()):
                case []:
                    pass
                case [v]:
                    coords[v] = (coords[u][0] + 1, coords[u][1])
                    next_row.add(v)
                case _:
                    raise ValueError()
        row = next_row

    return coords


def add(a: Coord, b: Coord) -> Coord:
    return (a[0] + b[0], a[1] + b[1])


def diff(a: Coord, b: Coord) -> Coord:
    return (a[0] - b[0], a[1] - b[1])


def find_coord[T](graph: Graph[T], expected: dict[T, Coord], target: T) -> Coord | None:
    corners = (v for v in graph if node_type(graph, v) is NodeType.Corner)
    for corner in corners:
        for neighbor in graph[corner]:
            coords = coordinatize(graph, corner, neighbor)
            matches = all(
                diff(coords[v], coords[u]) == diff(expected[v], expected[u])
                for u, v in combinations(expected, 2)
            )
            if matches:
                u = next(iter(expected))
                return add(expected[u], diff(coords[target], coords[u]))
    return None


def main():
    file_path = sys.argv[1]
    contents = Path(file_path).read_text()

    graph = parse_contents(contents)

    part_1 = find_midpoint(graph)
    print(f"Part 1: {part_1}")

    EXPECTED = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    TARGET = 2026
    part_2 = find_coord(graph, EXPECTED, TARGET)
    print(f"Part 2: {part_2}")


if __name__ == "__main__":
    main()
