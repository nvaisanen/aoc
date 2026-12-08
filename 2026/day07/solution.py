import argparse
from dataclasses import dataclass

import numpy as np


def parse(filename):
    inst = {}
    with open(filename, "r") as f:
        for line in f:
            parts = line.strip().split()
            inst[parts[0]] = parts[1:]
    return inst


def parse2(filename):
    inst = []
    with open(filename, "r") as f:
        for line in f:
            inst.append(to_instruction(line))
    return inst


@dataclass
class Instruction:
    labels: list[str]
    coord: tuple[int, int] | None


# Every instruction is a linear equation
def solve(inst: list[Instruction], key: str) -> np.ndarray:
    variables = {}
    index = 0
    for clue in inst:
        for label in clue.labels:
            if label in variables:
                continue
            variables[label] = index
            index += 1

    A = np.zeros((len(inst) * 2, len(variables) * 2))
    b = np.zeros((len(inst) * 2,))
    for i, clue in enumerate(inst):
        inds = [variables[label] for label in clue.labels]
        if len(inds) == 1:
            A[2 * i, 2 * inds[0]] = 1
            A[2 * i + 1, 2 * inds[0] + 1] = 1
            b[2 * i] = clue.coord[0]
            b[2 * i + 1] = clue.coord[1]
            continue

        if len(inds) == 2:
            A[2 * i, 2 * inds[0]] = 1
            A[2 * i, 2 * inds[1]] = -1
            A[2 * i + 1, 2 * inds[0] + 1] = 1
            A[2 * i + 1, 2 * inds[1] + 1] = -1
            b[2 * i] = clue.coord[0]
            b[2 * i + 1] = clue.coord[1]
            continue

        if len(inds) == 3:
            A[2 * i, 2 * inds[0]] = 1
            A[2 * i, 2 * inds[1]] = -0.5
            A[2 * i, 2 * inds[2]] = -0.5
            A[2 * i + 1, 2 * inds[0] + 1] = 1
            A[2 * i + 1, 2 * inds[1] + 1] = -0.5
            A[2 * i + 1, 2 * inds[2] + 1] = -0.5
            b[2 * i] = 0
            b[2 * i + 1] = 0
            continue

        raise RuntimeError("Failed to build the matrix")

    x = np.linalg.lstsq(A, b)[0]
    ind = variables[key]
    return (round(x[2 * ind]), round(x[2 * ind + 1]))


def to_instruction(inst: str) -> Instruction:
    parts = inst.strip().split()
    if parts[2] == "at":
        x, y = map(int, parts[3].split(","))
        return Instruction([parts[0]], (x, y))

    if parts[-2] == "from":
        dx, dy = map(int, parts[2].split(","))
        return Instruction([parts[0], parts[-1]], (dx, dy))

    if parts[2] == "between":
        return Instruction([parts[0], parts[-3], parts[-1]], None)

    raise RuntimeError("Couldn't parse instruction")


def locate(key: str, inst: dict, positions: dict) -> tuple[int, int]:
    if key in positions:
        return positions[key]

    parts = inst[key]
    if parts[1] == "at":
        x, y = map(int, parts[2].split(","))
        return (x, y)

    if parts[-2] == "from":
        dx, dy = map(int, parts[1].split(","))
        other = locate(parts[-1], inst, positions)
        return (other[0] + dx, other[1] + dy)

    if parts[1] == "between":
        a = locate(parts[-3], inst, positions)
        b = locate(parts[-1], inst, positions)
        return ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)

    raise RuntimeError(f"Failed to parse {key}: {parts}")


def solution1(filename: str):
    inst = parse(filename)
    positions = {}
    pos = locate("SHOVEL", inst, positions)
    print(f"Part 1: {pos[0]},{pos[1]}")


def solution2(filename: str):
    inst = parse2(filename)
    pos = solve(inst, "X")
    print(f"Part 2: {pos[0]},{pos[1]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code solution")
    parser.add_argument("--input", type=str, required=True, help="Input file name")
    args = parser.parse_args()
    input_file = args.input
    solution1(input_file)
    solution2(input_file)
