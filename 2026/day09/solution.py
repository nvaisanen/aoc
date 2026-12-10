import argparse
import sys
from itertools import combinations


def cost(grid) -> int:
    mult = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    tot = 0
    for row, line in enumerate(grid):
        for col, c in enumerate(line):
            if c not in mult:
                continue
            _cost = mult[c] * (1 + row + 1000 * col)
            tot += _cost
    return tot


def fill_one(row: int, col: int, grid) -> bool:
    if grid[row][col] != ".":
        return False

    dir_options = [(-1, 0), (0, -1), (0, 1), (1, 0)]
    valid_dirs = {
        0: {"|", "F", "7"},
        1: {"-", "F", "L"},
        2: {"-", "7", "J"},
        3: {"|", "L", "J"},
    }

    must_dirs = []
    cand_dirs = []
    for i, dir in enumerate(dir_options):
        r = row + dir[0]
        c = col + dir[1]
        if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[r]):
            continue

        if grid[r][c] == ".":
            cand_dirs.append(i)
            continue

        if grid[r][c] in valid_dirs[i]:
            must_dirs.append(i)

    chosen = {
        (0, 1): "J",
        (0, 2): "L",
        (0, 3): "|",
        (1, 2): "-",
        (1, 3): "7",
        (2, 3): "F",
    }

    if len(must_dirs) == 2:
        grid[row][col] = chosen[tuple(must_dirs)]
        return True

    if len(must_dirs) == 1 and len(cand_dirs) == 1:
        grid[row][col] = chosen[tuple(sorted(must_dirs + cand_dirs))]
        return True

    if len(must_dirs) == 0 and len(cand_dirs) == 2:
        grid[row][col] = chosen[tuple(cand_dirs)]
        return True

    return False


def fill(grid):
    changed = True
    while changed:
        changed = False
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                b = fill_one(row, col, grid)
                changed = changed or b


def solution1(filename: str):
    with open(filename, "r") as f:
        grid = [list(line.strip()) for line in f]

    fill(grid)
    print("Part 1:", cost(grid))


def options(row: int, col: int, grid) -> list:
    if grid[row][col] != ".":
        return []

    dir_options = [(-1, 0), (0, -1), (0, 1), (1, 0)]
    valid_dirs = {
        0: {"|", "F", "7"},
        1: {"-", "F", "L"},
        2: {"-", "7", "J"},
        3: {"|", "L", "J"},
    }

    must_dirs = []
    cand_dirs = []
    for i, dir in enumerate(dir_options):
        r = row + dir[0]
        c = col + dir[1]
        if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[r]):
            continue

        if grid[r][c] == ".":
            cand_dirs.append(i)
            continue

        if grid[r][c] in valid_dirs[i]:
            must_dirs.append(i)

    chosen = {
        (0, 1): "J",
        (0, 2): "L",
        (0, 3): "|",
        (1, 2): "-",
        (1, 3): "7",
        (2, 3): "F",
    }

    if len(must_dirs) > 2:
        return []

    if len(must_dirs) == 2:
        return [chosen[tuple(must_dirs)]]

    if len(must_dirs) == 1:
        if len(cand_dirs) < 1:
            return []

        options = []
        for cand in cand_dirs:
            option = chosen[tuple(sorted([must_dirs[0], cand]))]
            options.append(option)
        return options

    options = []
    for comb in combinations(cand_dirs, 2):
        option = chosen[tuple(sorted(comb))]
        options.append(option)
    return options


next_dirs = {
    "|": [(-1, 0), (1, 0)],
    "-": [(0, -1), (0, 1)],
    "7": [(0, -1), (1, 0)],
    "F": [(0, 1), (1, 0)],
    "J": [(0, -1), (-1, 0)],
    "L": [(0, 1), (-1, 0)],
}

# How deep we want to search?
# This will be incremented in case needed
MAX_CREDITS = 1


def print_grid(grid):
    print()
    for line in grid:
        print("".join(line))


# false means not possible
# true means plausible
def recursive_fill(
    prev: tuple | None,
    cur: tuple,
    grid,
    plausibles: dict,
    start: tuple,
    credits: int,
    remaining: int,
) -> bool:
    row, col = cur
    if cur == start and prev is not None:
        if remaining == 0:
            print("Part 2:", cost(grid))
            raise RuntimeError("Done")

        # Too short loop, not the correct solution
        return False

    if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[row]):
        return False

    c = grid[row][col]
    if c == "#":
        # Shouldn't happen, defensive check
        return False

    if c == "." and credits < 0:
        # No conclusion, may be ok
        return True

    if c != ".":
        # Traverse to the next node as there is nothing to change here
        for dir in next_dirs[c]:
            _next = (row + dir[0], col + dir[1])
            if _next == prev:
                continue
            return recursive_fill(
                cur,
                _next,
                grid,
                plausibles,
                start,
                credits,
                remaining - 1,
            )

    # Explore which options are still possible
    possible = set()
    orig_plausible = plausibles[cur]
    plausible = orig_plausible.intersection(set(options(row, col, grid)))
    for option in plausible:
        grid[row][col] = option
        for dir in next_dirs[option]:
            _next = (row + dir[0], col + dir[1])
            if _next == prev:
                continue

            ret = recursive_fill(
                cur,
                _next,
                grid,
                plausibles,
                start,
                credits - 1,
                remaining - 1,
            )
            if ret:
                if credits < MAX_CREDITS:
                    # We are not at the starting level so we can short-circuit.
                    # Here we cannot make conclusive decisions as they depend on previous
                    # uncertain choices.
                    grid[row][col] = "."
                    return True
                possible.add(option)
            break

        # Revert back to original state, we cannot commit yet
        grid[row][col] = "."

    if len(possible) == 0:
        if credits == MAX_CREDITS:
            print(cur)
            print_grid(grid)
            raise RuntimeError("Something is wrong...")

        # Not a possible solution
        return False

    if credits == MAX_CREDITS:
        # Now we can update the pleasibles for the current node
        plausibles[cur] = possible

        if len(possible) == 1:
            # Only one candidate remains, so this must be the correct choice
            grid[row][col] = next(iter(possible))
            del plausibles[cur]

    return len(possible) > 0


def solution2(filename: str):
    global MAX_CREDITS

    sys.setrecursionlimit(100000)

    with open(filename, "r") as f:
        grid = [list(line.strip()) for line in f]

    # Compute the desired cycle length
    obst = sum(sum(c == "#" for c in line) for line in grid)
    length = len(grid) * len(grid[0]) - obst

    fill(grid)

    # Compute which options are plausible for each unfilled trace
    plausibles = {}
    for row, line in enumerate(grid):
        for col in range(len(line)):
            if line[col] != ".":
                continue
            plausibles[(row, col)] = set(options(row, col, grid))

    try:
        while MAX_CREDITS < 10:
            snap = len(plausibles)
            for row in range(len(grid)):
                for col in range(len(grid[row])):
                    if grid[row][col] != ".":
                        continue
                    recursive_fill(
                        None,
                        (row, col),
                        grid,
                        plausibles,
                        (row, col),
                        MAX_CREDITS,
                        length,
                    )

            if len(plausibles) == snap:
                # If no progress was made, search deeper
                MAX_CREDITS += 1
                print(MAX_CREDITS)
    except:
        print_grid(grid)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code solution")
    parser.add_argument("--input", type=str, required=True, help="Input file name")
    args = parser.parse_args()
    input_file = args.input
    solution1(input_file)
    solution2(input_file)
