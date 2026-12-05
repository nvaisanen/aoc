import argparse
import sys
from functools import partial
from itertools import product


def _append(a: int, cur: int) -> int:
    if cur == 0:
        return a
    return cur * 10 + a


def _multiply(a: int, cur: int) -> int:
    return cur * a


def _divide(a: int, cur: int) -> int:
    return cur // a


def _replace(a: int, b: int, cur: int) -> int:
    if cur == 0 and a == 0:
        return b

    prev = cur
    next = 0
    place = 1
    while prev > 0:
        digit = prev % 10
        prev //= 10
        if digit == a:
            digit = b
        next += place * digit
        place *= 10
    return next


def _oct(cur: int) -> int:
    place = 1
    while place < cur:
        place *= 8

    prev = cur
    next = 0
    while place > 0:
        digit = prev // place
        prev -= digit * place
        place //= 8
        next = 10 * next + digit
    return next


def _bksp(cur: int) -> int:
    return cur // 10


def parse(filename: str) -> list:
    with open(filename, "r") as f:
        buttons = [s[1:-1] for s in f.read().strip().split()]

    actions = []
    for button in buttons:
        if len(button) == 1:
            action = partial(_append, int(button))
        elif button[0] == "*":
            action = partial(_multiply, int(button[1]))
        elif button[0] == "/":
            action = partial(_divide, int(button[1]))
        elif button[1] == "-":
            action = partial(_replace, int(button[0]), int(button[3]))
        elif button == "oct":
            action = _oct
        elif button == "bksp":
            action = _bksp
        else:
            raise ValueError(f"Not supported: {button}")
        actions.append(action)
    return actions


def solution1(filename: str):
    actions = parse(filename)
    values = set()
    for presses in range(4):
        for comb in product(actions, repeat=presses):
            cur = 0
            for action in comb:
                cur = action(cur)
            values.add(cur)

    total = sum(values)
    print("Part 1: ", total)


def explore(cur, actions, visited):
    if cur in visited:
        return

    visited.add(cur)
    for action in actions:
        next = action(cur)
        if next > 9999:
            continue
        explore(next, actions, visited)


def solution2(filename: str):
    sys.setrecursionlimit(10000)

    actions = parse(filename)
    values = set()
    explore(0, actions, values)
    total = sum(values)
    print("Part 2: ", total)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code solution")
    parser.add_argument("--input", type=str, required=True, help="Input file name")
    args = parser.parse_args()
    input_file = args.input
    solution1(input_file)
    solution2(input_file)
