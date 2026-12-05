import fileinput
from copy import copy
from itertools import product
from typing import Iterator, Sequence


def check_rainbow(pattern: Sequence[str], barcode: Sequence[str]) -> bool:
    for i, colour in enumerate(barcode):
        if colour != "?" and colour != pattern[i % len(pattern)]:
            return False
    return True


def rainbow_checker_and_filler(pattern: list[str], barcode: Sequence[str]) -> bool:
    for i, colour in enumerate(barcode):
        if colour == "?":  # colour in patter does not matter
            pass
        elif pattern[i % len(pattern)] == "?":  # colour is a colour and no ?
            # print("Filling in a ", colour)
            pattern[i % len(pattern)] = colour
        elif colour != pattern[i % len(pattern)]:
            # print("fail", "".join(pattern))
            return False
    return True


def better_pattern_generator(barcode: list[str]) -> Iterator[list[str]]:
    for length in range(1, len(barcode) + 1):
        pattern_option = barcode[:length]

        n_illegible_colours = pattern_option.count("?")
        illegible_options = product("roygbv", repeat=n_illegible_colours)
        if n_illegible_colours == 0:
            yield pattern_option
            continue

        for option in illegible_options:
            new_option: list[str] = copy(pattern_option)
            for one_coulor in option:
                new_option[new_option.index("?")] = one_coulor
            yield new_option


barcodes: list[list[str]] = []

for line in fileinput.input():
    barcodes.append(list(line.strip()))

total = 0
for barcode in barcodes:
    for pattern in better_pattern_generator(barcode):
        if check_rainbow(pattern, barcode):
            total += len(pattern)
            break

print(f"Part 1: {total}")

one_giant_barcode = list("".join(["".join(barcode) for barcode in barcodes]))

for length in range(1, len(one_giant_barcode)):
    if rainbow_checker_and_filler(one_giant_barcode[:length], one_giant_barcode):
        print(f"Part 2: {length}")
        break
