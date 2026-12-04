import sys
from pathlib import Path


def strike(barcode: str, start: int, step: int) -> bool:
    uniq = set(barcode[start::step])
    return len(uniq) == 1 or (len(uniq) == 2 and "?" in uniq)


def try_num_instructions(barcode: str, n: int) -> bool:
    return all(strike(barcode, start, n) for start in range(n))


def find_num_required_instructions(barcode: str) -> int:
    it = (n for n in range(1, len(barcode)) if try_num_instructions(barcode, n))
    res = next(it, None)
    return res if res is not None else len(barcode)


def main() -> None:
    file_path = sys.argv[1]
    contents = Path(file_path).read_text()

    barcodes = contents.strip().splitlines()
    part_1 = sum(map(find_num_required_instructions, barcodes))
    print(f"Part 1: {part_1}")

    one_barcode = "".join(barcodes)
    part_2 = find_num_required_instructions(one_barcode)
    print(f"Part 2: {part_2}")


if __name__ == "__main__":
    main()
