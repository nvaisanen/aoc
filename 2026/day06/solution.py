import argparse
from collections import defaultdict
from math import sqrt

import matplotlib.pyplot as plt


def parse(filename: str) -> dict:
    connections = defaultdict(set)
    with open(filename, "r") as f:
        for line in f:
            parts = line.strip().split("-")
            src = int(parts[0])
            for s in parts[1].split(","):
                dst = int(s)
                connections[src].add(dst)
                connections[dst].add(src)
    return connections


def bfs(start: int, steps: int, connections: dict) -> list[int]:
    visited = set()
    visited.add(start)
    queue = [start]
    step = 0
    while len(queue) > 0 and step < steps:
        next = []
        for src in queue:
            for dst in list(connections[src]):
                if dst in visited:
                    continue
                visited.add(dst)
                next.append(dst)
        queue = next
        step += 1
    return queue


def distance(start: int, target: int, connections: dict) -> int:
    visited = set()
    visited.add(start)
    queue = [start]
    step = 0
    while len(queue) > 0:
        next = []
        for src in queue:
            for dst in list(connections[src]):
                if dst in visited:
                    continue
                if dst == target:
                    return step + 1
                visited.add(dst)
                next.append(dst)
        queue = next
        step += 1
    return -1


def solution1(filename: str):
    connections = parse(filename)
    side = round(sqrt(len(connections)))
    steps = side - 1
    corners = []
    for src, dst in connections.items():
        if len(dst) == 2:
            corners.append(src)

    # Use 3 corners so that we don't pick just two diagonal ones
    a = bfs(corners[0], steps, connections)
    b = bfs(corners[1], steps, connections)
    c = bfs(corners[2], steps, connections)
    result = list(set(a).intersection(set(b)).intersection(c))
    print("Part 1:", result[0])


def candidates(src: tuple[int, int], distance: int) -> set[tuple[int, int]]:
    cands = []
    for i in range(distance + 1):
        cands.append((src[0] + i, src[1] + distance - i))
        cands.append((src[0] - i, src[1] + distance - i))
        cands.append((src[0] + i, src[1] - distance + i))
        cands.append((src[0] - i, src[1] - distance + i))
    return set(cands)


def compute_options(ids, positions, target, connections, visualize=False):
    distances = [distance(id, target, connections) for id in ids]
    cands = [candidates(positions[i], distances[i]) for i in range(len(positions))]
    valid = cands[0]
    for cand in cands[1:]:
        valid = valid.intersection(cand)

    if visualize:
        for cand in cands:
            plt.scatter(*zip(*cand))
        plt.show()

    return valid


def solution2(filename: str):
    connections = parse(filename)
    side = round(sqrt(len(connections)))

    ids = [1, 2, 3]
    positions = [(47, 30), (29, 59), (56, 35)]
    target = 2026

    # Find the corner IDs
    corners = []
    for src, dst in connections.items():
        if len(dst) == 2:
            corners.append(src)

    # Find an adjacent corner to the first one
    corner0 = corners[0]
    corner1 = None
    for corner in corners[1:]:
        d = distance(corner0, corner, connections)
        if d == side - 1:
            corner1 = corner
            break

    if corner1 == None:
        raise RuntimeError("Something went wrong")

    # Compute the options for the two adjacent corners
    options0 = compute_options(ids, positions, corner0, connections)
    options1 = compute_options(ids, positions, corner1, connections)

    # Find the pair of positions that are grid-aligned and correct distance apart
    corner0_pos = None
    corner1_pos = None
    for pos0 in options0:
        for pos1 in options1:
            if pos0[0] != pos1[0] and pos0[1] != pos1[1]:
                continue

            dist = abs(pos0[0] - pos1[0]) + abs(pos0[1] - pos1[1])
            if dist == side - 1:
                corner0_pos = pos0
                corner1_pos = pos1

    if corner0_pos is None or corner1_pos is None:
        raise RuntimeError("Corner positions not found")

    # Compute the taget position
    target_options = compute_options(
        [corner0, corner1, *ids],
        [corner0_pos, corner1_pos, *positions],
        target,
        connections,
    )
    if len(target_options) > 1:
        raise RuntimeError("Target not found")

    target_positions = next(iter(target_options))
    print(f"Part 2: {target_positions[0]},{target_positions[1]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code solution")
    parser.add_argument("--input", type=str, required=True, help="Input file name")
    args = parser.parse_args()
    input_file = args.input
    solution1(input_file)
    solution2(input_file)
