import sys
from pathlib import Path


def is_streak(barcode: str, start: int, step: int) -> bool:
    return len(set(barcode[start::step]) - {"?"}) <= 1


def has_period(barcode: str, period: int) -> bool:
    return all(is_streak(barcode, start, period) for start in range(period))


def min_required_instructions(barcode: str) -> int:
    return next(
        (n for n in range(1, len(barcode)) if has_period(barcode, n)),
        len(barcode),
    )


def main() -> None:
    file_path = sys.argv[1]
    contents = Path(file_path).read_text()

    barcodes = contents.strip().splitlines()
    part_1 = sum(map(min_required_instructions, barcodes))
    print(f"Part 1: {part_1}")

    one_barcode = "".join(barcodes)
    part_2 = min_required_instructions(one_barcode)
    print(f"Part 2: {part_2}")


if __name__ == "__main__":
    main()
