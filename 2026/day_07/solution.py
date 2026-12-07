import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

type Node = str


@dataclass(frozen=True, slots=True)
class At:
    pos: tuple[int, int]


@dataclass(frozen=True, slots=True)
class From:
    source: Node
    delta: tuple[int, int]


@dataclass(frozen=True, slots=True)
class Between:
    source1: Node
    source2: Node


type Instruction = tuple[Node, At | From | Between]


def parse_instructions(contents: str) -> list[Instruction]:

    def parse_vec(s: str) -> tuple[int, int]:
        x, y = s.split(",")
        return int(x), int(y)

    def parse_line(line: str) -> Instruction:
        node, rest = line.split(" is", 1)
        if rest.startswith(" at "):
            return node, At(parse_vec(rest.removeprefix(" at ")))
        elif rest.startswith(" between "):
            source1, source2 = rest.removeprefix(" between ").split(" and ", 1)
            return node, Between(source1, source2)
        elif "from" in rest:
            vec, source = rest.split(" from ", 1)
            return node, From(source, parse_vec(vec))
        else:
            raise ValueError(f"Could not parse: {line}")

    return list(map(parse_line, contents.splitlines()))


def collect_nodes(instructions: list[Instruction]) -> list[Node]:
    nodes: set[Node] = set()
    for node, instr in instructions:
        nodes.add(node)
        match instr:
            case At():
                pass
            case From(s, _):
                nodes.add(s)
            case Between(s1, s2):
                nodes.add(s1)
                nodes.add(s2)
    return sorted(nodes)


type Vec = list[Fraction]
type Mat = list[list[Fraction]]


def make_equations(
    instructions: list[Instruction], nodes: list[Node]
) -> tuple[Mat, Mat]:
    idx = {n: i for i, n in enumerate(nodes)}

    def make_equation(instruction: Instruction) -> tuple[Vec, Vec]:
        row = [Fraction(0)] * len(idx)
        node, instr = instruction
        match instr:
            case At((x, y)):
                row[idx[node]] = Fraction(1)
                return row, [Fraction(x), Fraction(y)]
            case From(s, (x, y)):
                row[idx[node]] = Fraction(1)
                row[idx[s]] = Fraction(-1)
                return row, [Fraction(x), Fraction(y)]
            case Between(s1, s2):
                row[idx[node]] = Fraction(2)
                row[idx[s1]] = Fraction(-1)
                row[idx[s2]] = Fraction(-1)
                return row, [Fraction(0), Fraction(0)]

    a: Mat = []
    b: Mat = []
    for row, rhs in map(make_equation, instructions):
        a.append(row)
        b.append(rhs)

    return a, b


def reduced_row_echelon_form(a: Mat, b: Mat) -> tuple[Mat, Mat]:
    a = [row[:] for row in a]
    b = [row[:] for row in b]

    h, k = 0, 0
    m, n, p = len(a), len(a[0]), len(b[0])

    while h < m and k < n:
        i_max = max(range(h, m), key=lambda i: abs(a[i][k]))
        if a[i_max][k] == 0:
            k += 1
            continue

        a[h], a[i_max] = a[i_max], a[h]
        b[h], b[i_max] = b[i_max], b[h]

        pivot = a[h][k]
        for j in range(k, n):
            a[h][j] /= pivot

        for j in range(p):
            b[h][j] /= pivot

        for i in range(m):
            if i == h or a[i][k] == 0:
                continue
            f = a[i][k]
            for j in range(k, n):
                a[i][j] -= f * a[h][j]

            for j in range(p):
                b[i][j] -= f * b[h][j]

        h += 1
        k += 1

    return a, b


def partial_solve(a: Mat, b: Mat) -> list[Vec | None]:
    a, b = reduced_row_echelon_form(a, b)

    sol: list[Vec | None] = [None] * len(a[0])

    for row, rhs in zip(a, b):
        nonzeros = [i for i, x in enumerate(row) if x != 0]
        match nonzeros:
            case [i]:
                sol[i] = rhs
            case _:
                pass

    return sol


def solve(instructions: list[Instruction]) -> dict[Node, Vec | None]:
    nodes = collect_nodes(instructions)
    a, b = make_equations(instructions, nodes)
    sol = partial_solve(a, b)
    return dict(zip(nodes, sol))


def main() -> None:
    file_path = sys.argv[1]
    contents = Path(file_path).read_text()

    instructions = parse_instructions(contents)
    sol = solve(instructions)

    part_1 = sol["SHOVEL"]
    print(f"Part 1: {part_1}")

    part_2 = sol["X"]
    print(f"Part 2: {part_2}")


if __name__ == "__main__":
    main()
