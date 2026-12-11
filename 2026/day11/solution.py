import argparse
from collections import defaultdict
from copy import deepcopy
from dataclasses import dataclass


def solution1(filename: str):
    acc = 2026
    with open(filename, "r") as f:
        for line in f:
            cmd = line[6:].strip()
            if cmd.find("if") >= 0:
                cmd = cmd + " else acc"
            acc = eval(cmd)

    print("Part 1:", acc)


@dataclass
class Condition:
    less_than: bool
    value: int


@dataclass
class Instruction:
    acc_sign: int
    offset: int
    cond: Condition | None


def to_instruction(line: str) -> Instruction:
    ind = line.find("if")
    if ind >= 0:
        expr = line[:ind]
        cond = line[ind + 2 :]
    else:
        expr = line
        cond = None

    parts = expr.split()
    if parts[0] == "acc":
        acc_sign = 1
        offset = int(parts[2])
        if parts[1] == "-":
            offset = -offset
    else:
        acc_sign = -1 if parts[1] == "-" else 1
        offset = int(parts[0])

    return Instruction(
        acc_sign=acc_sign,
        offset=offset,
        cond=(
            None
            if cond is None
            else Condition(less_than=cond.find("<") >= 0, value=int(cond.split()[-1]))
        ),
    )


@dataclass
class Range:
    min: int
    max: int
    count: int


# Split range based on a condition
# First True range and then False range
def split(r: Range, cond: Condition | None) -> list[Range | None]:
    if cond is None:
        return [r]

    if cond.less_than:
        cands = [(r.min, min(r.max, cond.value - 1)), (max(r.min, cond.value), r.max)]
    else:
        cands = [(max(r.min, cond.value + 1), r.max), (r.min, min(r.max, cond.value))]

    return [Range(min, max, r.count) if min <= max else None for min, max in cands]


# Map a single range based on the instruction
def apply_range(r: Range, inst: Instruction) -> list[Range]:
    def apply(acc: int) -> int:
        return inst.acc_sign * acc + inst.offset

    ranges = split(r, inst.cond)
    out = []
    for i, limits in enumerate(ranges):
        if limits is None:
            continue

        if i == 0:
            min = apply(limits.min)
            max = apply(limits.max)
            if inst.acc_sign < 0:
                min, max = max, min
            out.append(Range(min, max, limits.count))
        else:
            out.append(deepcopy(limits))
    return out


# Merge overlapping ranges while tracking the multiplicity
def merge(ranges: list[Range]) -> list[Range]:
    # (value, multiplicity diff)
    critical_points = defaultdict(int)
    for r in ranges:
        critical_points[r.min] += r.count
        critical_points[r.max + 1] -= r.count
    critical_points = [(k, v) for k, v in critical_points.items()]
    critical_points.sort()

    merged = []
    start, count = critical_points[0]
    for value, diff in critical_points[1:]:
        if count > 0:
            merged.append(Range(start, value - 1, count))
        start = value
        count += diff

    if count > 0:
        merged.append(Range(start, value - 1, count))
    return merged


def apply_all(ranges: list[Range], inst: Instruction) -> list[Range]:
    next_ranges = []
    for r in ranges:
        next_ranges.extend(apply_range(r, inst))
    return merge(next_ranges)


def solution2(filename: str):
    instructions = []
    with open(filename, "r") as f:
        for line in f:
            instructions.append(to_instruction(line[6:].strip()))

    inf = 2**100
    ranges = [Range(-inf, inf, 1)]
    for inst in instructions:
        ranges = apply_all(ranges, inst)

    target = 2026
    for r in ranges:
        if r.min <= target and r.max >= target:
            print("Part 2:", r.count)
            return

    raise RuntimeError("Not found")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code solution")
    parser.add_argument("--input", type=str, required=True, help="Input file name")
    args = parser.parse_args()
    input_file = args.input
    solution1(input_file)
    solution2(input_file)
