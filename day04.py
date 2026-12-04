import fileinput
from itertools import product
from typing import Iterator


def check_rainbow(pattern: tuple[str, ...], barcode: list[str]) -> bool:
    for i, colour in enumerate(barcode):
        if colour != "?" and colour != pattern[i % len(pattern)]:
            return False
    return True


def pattern_generator(max_length: int = 9) -> Iterator[tuple[str, ...]]:
    for length in range(1, max_length):
        for combination in product("roygbv", repeat=length):
            yield combination


barcodes: list[list[str]] = []

for line in fileinput.input():
    barcodes.append(list(line.strip()))

total = 0
for barcode in barcodes:
    for pattern in pattern_generator():
        if check_rainbow(pattern, barcode):
            total += len(pattern)
            break

print(f"Part 1: {total}")

one_giant_barcode = "".join(["".join(barcode) for barcode in barcodes])
