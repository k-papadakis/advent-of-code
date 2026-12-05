import itertools
import sys
from collections.abc import Generator, Iterable
from dataclasses import dataclass
from functools import reduce
from pathlib import Path


@dataclass
class Append:
    digit: int


@dataclass
class Multiply:
    multiplier: int


@dataclass
class Divide:
    divisor: int


@dataclass
class Replace:
    old: int
    new: int


@dataclass
class Octal:
    pass


@dataclass
class Backspace:
    pass


type Button = Append | Multiply | Divide | Replace | Octal | Backspace
type Screen = int


def parse_buttons(contents: str) -> list[Button]:
    def parse_button(s: str) -> Button:
        if s.startswith("*"):
            return Multiply(int(s[1:]))
        elif s.startswith("/"):
            return Divide(int(s[1:]))
        elif "->" in s:
            a, b = s.split("->", 1)
            return Replace(int(a), int(b))
        elif s == "oct":
            return Octal()
        elif s == "bksp":
            return Backspace()
        else:
            return Append(int(s))

    return [parse_button(x.strip(" [")) for x in contents.split("]")[:-1]]


def press_button(screen: Screen, button: Button) -> Screen:
    match button:
        case Append(digit):
            return 10 * screen + digit
        case Multiply(multiplier):
            return multiplier * screen
        case Divide(divisor):
            return screen // divisor
        case Replace(old, new):
            n, e, s = screen, 1, 0
            while n:
                n, r = divmod(n, 10)
                s += e * (r if r != old else new)
                e *= 10
            return s if s != old else new
        case Octal():
            n, e, s = screen, 1, 0
            while n:
                n, r = divmod(n, 8)
                s += e * r
                e *= 10
            return s
        case Backspace():
            return screen // 10


def iter_button_sequences(
    available_buttons: Iterable[Button], max_presses: int
) -> Generator[tuple[Button, ...]]:
    for num_buttons in range(max_presses + 1):
        yield from itertools.product(available_buttons, repeat=num_buttons)


def press_button_sequence(buttons: Iterable[Button]) -> int:
    return reduce(press_button, buttons, 0)


def reachable_screens(available_buttons: list[Button]) -> list[Screen]:
    reachable: set[Screen] = set()
    stack = [0]

    while stack:
        screen = stack.pop()

        if screen in reachable:
            continue
        reachable.add(screen)

        for button in available_buttons:
            next_screen = press_button(screen, button)
            if next_screen < 10**4:
                stack.append(next_screen)

    return sorted(reachable)


def main():
    file_path = sys.argv[1]
    contents = Path(file_path).read_text()

    available_buttons = parse_buttons(contents)
    part_1 = sum(
        set(
            map(
                press_button_sequence,
                iter_button_sequences(available_buttons, 3),
            )
        )
    )
    print(f"Part 1: {part_1}")

    part_2 = sum(reachable_screens(available_buttons))
    print(f"Part 2: {part_2}")


if __name__ == "__main__":
    main()
