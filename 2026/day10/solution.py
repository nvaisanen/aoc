import argparse
from heapq import heapify, heappop, heappush


def parse(filename: str) -> list:
    grids = []
    with open(filename, "r") as f:
        grid = []
        for line in f:
            line = line.strip()
            if line == "":
                grids.append(grid)
                grid = []
                continue
            grid.append(list(line))

    if len(grid) > 0:
        grids.append(grid)
    return grids


def path_length(start: tuple, grid) -> int:
    queue = [start]
    visited = set()
    visited.add(start)
    steps = 0
    while len(queue) > 0:
        next = []
        for p in queue:
            for dir in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                n = (p[0] + dir[0], p[1] + dir[1])
                if n in visited:
                    continue

                tile = grid[n[0]][n[1]]
                if tile == "#":
                    continue

                if tile == "S":
                    return steps + 1

                visited.add(n)
                next.append(n)
        queue = next
        steps += 1

    raise RuntimeError("Path not found")


def solution1(filename: str):
    grids = parse(filename)

    tot = 1
    for grid in grids:
        steps = 0
        for row, line in enumerate(grid):
            for col, c in enumerate(line):
                if c == "@":
                    length = path_length((row, col), grid)
                    steps += length
        tot *= steps

    print("Part 1:", tot)


def costs(start: tuple, grid) -> dict:
    queue = [start]
    visited = {}
    visited[start] = 0
    steps = 0
    while len(queue) > 0:
        next = []
        for p in queue:
            for dir in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                n = (p[0] + dir[0], p[1] + dir[1])
                if n in visited:
                    continue

                tile = grid[n[0]][n[1]]
                if tile == "#":
                    continue

                visited[n] = steps + 1
                next.append(n)
        queue = next
        steps += 1
    return visited


# A* algorithm
def min_instructions(start: list[tuple], grid) -> int:
    # Evaluate the minimum costs to reach the shelter
    min_costs = []
    for row, line in enumerate(grid):
        for col, c in enumerate(line):
            if c == "S":
                min_costs.append(costs((row, col), grid))

    # Conservative estimation about the steps still required
    def min_steps(robots: list[tuple]):
        return max(min_costs[i][p] for i, p in enumerate(robots))

    # Heuristic cost, steps so far, state
    queue = [(min_steps(start), 0, start)]
    heapify(queue)
    visited = {}
    visited[tuple(start)] = 0
    while len(queue) > 0:
        _, steps, robots = heappop(queue)
        if all(grid[p[0]][p[1]] == "S" for p in robots):
            return steps

        steps += 1
        for dir in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            next_robots = [p for p in robots]
            for i, p in enumerate(robots):
                n = (p[0] + dir[0], p[1] + dir[1])
                if grid[n[0]][n[1]] == "#":
                    continue
                next_robots[i] = n

            state = tuple(next_robots)
            if state in visited and visited[state] <= steps:
                continue

            visited[state] = steps
            heappush(queue, (min_steps(next_robots) + steps, steps, next_robots))

    raise RuntimeError("Not found")


def solution2(filename: str):
    grids = parse(filename)

    tot = 1
    for grid in grids:
        robots = []
        for row, line in enumerate(grid):
            for col, c in enumerate(line):
                if c == "@":
                    robots.append((row, col))
        steps = min_instructions(robots, grid)
        tot *= steps

    print("Part 2:", tot)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code solution")
    parser.add_argument("--input", type=str, required=True, help="Input file name")
    args = parser.parse_args()
    input_file = args.input
    solution1(input_file)
    solution2(input_file)
