import sys
from dataclasses import dataclass
from pathlib import Path

type Vec = tuple[int, int]

type Node = str

SHOVEL: Node = "SHOVEL"


@dataclass
class At:
    pos: Vec


@dataclass
class From:
    source: Node
    delta: Vec


@dataclass
class Between:
    source1: Node
    source2: Node


type Instruction = At | From | Between


def parse_instructions(contents: str) -> dict[Node, Instruction]:

    def parse_vec(s: str) -> Vec:
        x, y = s.split(",")
        return int(x), int(y)

    def parse_line(line: str) -> tuple[Node, Instruction]:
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

    return dict(map(parse_line, contents.splitlines()))


def add(a: Vec, b: Vec) -> Vec:
    return (a[0] + b[0], a[1] + b[1])


def find_node(instructions: dict[Node, Instruction], node: Node) -> Vec:
    match instructions[node]:
        case At(pos):
            return pos
        case From(source, delta):
            return add(delta, find_node(instructions, source))
        case Between(source1, source2):
            a = find_node(instructions, source1)
            b = find_node(instructions, source2)
            c = add(a, b)
            return (c[0] // 2, c[1] // 2)


def main() -> None:
    file_path = sys.argv[1]
    contents = Path(file_path).read_text()

    instructions = parse_instructions(contents)
    part_1 = find_node(instructions, SHOVEL)
    print(f"Part 1: {part_1}")


if __name__ == "__main__":
    main()
