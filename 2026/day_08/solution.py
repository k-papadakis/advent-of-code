import sys
from pathlib import Path


def parse_seed_and_params(contents: str) -> tuple[str, int, int]:
    lines = contents.strip().splitlines()
    seed = lines[0].removeprefix("Seed: ").strip()
    pw_start = lines[1].removeprefix("Password start: ")
    pw_len = lines[2].removeprefix("Password length: ")
    return seed, int(pw_start), int(pw_len)


def naive_find_password(seed: str, pw_start: int, pw_len: int) -> str:
    pw_start = pw_start - 1
    s = seed
    i = 0
    while len(s) < pw_start + pw_len:
        s = s + s[i : i + i + 1][::-1]
        i += 1
    return s[pw_start : pw_start + pw_len]


def main() -> None:
    file_path = sys.argv[1]
    contents = Path(file_path).read_text()
    seed, pw_start, pw_len = parse_seed_and_params(contents)

    part_1 = naive_find_password(seed, pw_start, pw_len)
    print(f"Part 1: {part_1}")


if __name__ == "__main__":
    main()
