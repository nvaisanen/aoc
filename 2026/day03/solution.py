import argparse


def solution1(filename: str):
    with open(filename, "r") as f:
        grid = [line.strip() for line in f.read().splitlines()]

    count = 0
    for row, line in enumerate(grid):
        trees = []
        for col, c in enumerate(line):
            if c == "#":
                trees.append((row, col))

        for i, p in enumerate(trees):
            for q in trees[i + 1 :]:
                side = q[1] - p[1]
                row = p[0] + side
                if row >= len(grid):
                    break

                if grid[row][p[1]] == "#" and grid[row][q[1]] == "#":
                    count += 1

    print("Part 1: ", count)


# Count only the squares where p is the top left corner and sides are
# defined clockwise from pq.
def solution2(filename: str):
    trees = set()
    with open(filename, "r") as f:
        for row, line in enumerate(f):
            for col, c in enumerate(line.strip()):
                if c == "#":
                    trees.add((row, col))

    count = 0
    tree_list = sorted(trees)
    for i, p in enumerate(tree_list):
        for q in tree_list[i + 1 :]:
            dr = q[0] - p[0]
            dc = q[1] - p[1]
            if dc <= 0:
                continue

            dr0 = dc
            dc0 = -dr
            adjacent = (p[0] + dr0, p[1] + dc0)
            opposite = (p[0] + dr + dr0, p[1] + dc + dc0)
            if adjacent in trees and opposite in trees:
                count += 1

    print("Part 2: ", count)


# Counts all the squares four times as each side adds one to count
def solution2_orig(filename: str):
    trees = set()
    with open(filename, "r") as f:
        for row, line in enumerate(f):
            for col, c in enumerate(line.strip()):
                if c == "#":
                    trees.add((row, col))

    count = 0
    tree_list = list(trees)
    for i, p in enumerate(tree_list):
        for q in tree_list[i + 1 :]:
            dr = q[0] - p[0]
            dc = q[1] - p[1]
            for dr0, dc0 in ((-dc, dr), (dc, -dr)):
                adjacent = (p[0] + dr0, p[1] + dc0)
                opposite = (p[0] + dr + dr0, p[1] + dc + dc0)
                if adjacent in trees and opposite in trees:
                    count += 1

    print("Part 2: ", count // 4)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code solution")
    parser.add_argument("--input", type=str, required=True, help="Input file name")
    args = parser.parse_args()
    input_file = args.input
    solution1(input_file)
    solution2(input_file)
