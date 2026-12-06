import sys
from collections import defaultdict
from pathlib import Path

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

    return graph


def find_midpoint[T](graph: Graph[T]) -> T:
    corners = [u for u, vs in graph.items() if len(vs) == 2]
    assert len(corners) == 4

    levels = [{c} for c in corners]
    visited: list[set[int]] = [set() for _ in range(4)]

    while not (intersection := set.intersection(*levels)):
        for i in range(4):
            next_level = {v for u in levels[i] for v in graph[u] if v not in visited[i]}
            levels[i] = next_level
            visited[i] |= next_level

    assert len(intersection) == 1
    return intersection.pop()


def main():
    file_path = sys.argv[1]
    contents = Path(file_path).read_text()

    graph = parse_contents(contents)

    part_1 = find_midpoint(graph)
    print(f"Part 1: {part_1}")


if __name__ == "__main__":
    main()
