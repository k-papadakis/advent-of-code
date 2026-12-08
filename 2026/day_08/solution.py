import math
import sys
from pathlib import Path


def parse_seed_and_params(contents: str) -> tuple[str, int, int]:
    lines = contents.strip().splitlines()
    seed = lines[0].removeprefix("Seed: ").strip()
    pw_start = lines[1].removeprefix("Password start: ")
    pw_len = lines[2].removeprefix("Password length: ")
    return seed, int(pw_start), int(pw_len)


def find_letter(seed_len: int, pos: int) -> int:
    # Let l be the length of the seed.
    # Let n be the step number.
    # b[n] := l + 1+...+n = l + n(n+1)/2 is the size of the string after step n
    # Let i[n] be the position of a letter after step n
    # By definition that letter came from i[n-1] = n + (b[n] - i[n])
    # Also, since b[n-1] < i[n] <= b[n], we can use the right inequality to get
    # n >= (-1 + sqrt(1 + 8 (i[n] - l))) / 2
    while pos > seed_len:
        n = math.ceil((-1 + math.sqrt(1 + 8 * (pos - seed_len))) / 2)
        size = seed_len + (n * (n + 1)) // 2
        pos = n + (size - pos)
    return pos


def find_password(seed: str, pw_start: int, pw_len: int) -> str:
    return "".join(
        seed[find_letter(len(seed), i_n) - 1]
        for i_n in range(pw_start, pw_start + pw_len)
    )


def main() -> None:
    file_path = sys.argv[1]
    contents = Path(file_path).read_text()
    seed, pw_start, pw_len = parse_seed_and_params(contents)

    part_1 = find_password(seed, pw_start, pw_len)
    print(f"Part 1: {part_1}")

    part_2 = find_password(seed, pw_start + 10**14, pw_len)
    print(f"Part 2: {part_2}")


if __name__ == "__main__":
    main()
