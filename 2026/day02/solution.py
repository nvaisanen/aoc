import argparse

"""
Number of colors = M
Size of the input = N

Part 1: O(M + N), modular arithmetic
Part 2: O(M + N), counting sort
"""

order = "roygbv"


def solution1(filename: str):
    pos = {c: i for i, c in enumerate(order)}
    with open(filename, "r") as f:
        line = f.read().strip()

    distance = 0
    cur = 0
    for c in line:
        next = pos[c]
        diff = next - cur
        if diff <= 0:
            diff += len(order)
        distance += diff
        cur = next
    print("Part 1: ", distance)


def solution2(filename: str):
    optimal = order[0] + order[:0:-1]
    pos = {c: i for i, c in enumerate(optimal)}
    with open(filename, "r") as f:
        line = f.read().strip()

    # Counting sort
    counts = [0] * len(order)
    for c in line:
        counts[pos[c]] += 1

    # Compute the distance from counts
    distance = 0
    cur = 0
    for i, count in enumerate(counts):
        if count == 0:
            continue
        distance -= i - cur
        distance += len(order) * count
        cur = i
    print("Part 2: ", distance)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code solution")
    parser.add_argument("--input", type=str, required=True, help="Input file name")
    args = parser.parse_args()
    input_file = args.input
    solution1(input_file)
    solution2(input_file)
