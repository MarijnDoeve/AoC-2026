import fileinput
from collections import defaultdict, deque
from enum import Enum
from itertools import product


def press_button(display: str, button: str) -> str:
    before = display

    if button == "[oct]":
        display = _btn_oct(display)
    elif button == "[bksp]":
        display = _btn_bksp(display)
    elif len(button) == 3:
        display = _btn_number(display, button[1])
    elif button[1] == "*":
        display = _btn_multiply(display, button[2])
    elif button[1] == "/":
        display = _btn_divide(display, button[2])
    elif button[2:4] == "->":
        display = _btn_replace(display, button[1], button[4])
    else:
        raise ValueError("PANIC!", button)

    return display if len(display) <= 4 else before


def _btn_number(display: str, number: str) -> str:
    return number if display == "0" else display + number


def _btn_multiply(display: str, number: str) -> str:
    return str(int(display) * int(number))


def _btn_divide(display: str, number: str) -> str:
    return str(int(display) // int(number))


def _btn_replace(display: str, number: str, replacement: str) -> str:
    return display.replace(number, replacement)


def _btn_oct(display: str) -> str:
    return oct(int(display))[2:]


def _btn_bksp(display: str) -> str:
    return "0" if len(display) == 1 else display[:1]


buttons = fileinput.input().readline().strip().split()

visited: set[str] = set()

for length in range(3):
    for button_seq in product(buttons, repeat=length + 1):
        display = "0"
        for button in button_seq:
            display = press_button(display, button)

        visited.add(display)

print(f"Part 1: {sum(int(x) for x in visited)}")

queue: deque[tuple[str, str]] = deque([("0", button) for button in buttons])
visited = set()

while True:
    try:
        display, button = queue.popleft()
    except IndexError:
        break

    result = press_button(display, button)
    if result in visited:
        continue

    visited.add(result)

    for button in buttons:
        queue.append((result, button))

print(f"Part 2: {sum(int(x) for x in visited)}")
