import argparse
from math import sqrt


def parse(filename):
    with open(filename, "r") as f:
        lines = [line.split(":")[-1].strip() for line in f]
    return lines[0], int(lines[1]), int(lines[2])


def generate(seed: str, min_length: int) -> str:
    gen = seed
    n = 1
    while len(gen) < min_length:
        i = n - 1
        sub = gen[i : i + n]
        gen = gen + sub[::-1]
        n += 1
    return gen


def solution1(filename: str):
    seed, start, length = parse(filename)
    gen = generate(seed, start + length)
    i = start - 1
    password = gen[i : i + length]
    print("Part 1:", password)


def fast_password(seed: str, start: int, length: int) -> str:
    def len_after(steps: int) -> int:
        return len(seed) + steps * (steps + 1) // 2

    min_length = start + length

    # Compute the total steps to reach the minimum length
    # Could be done faster, but this is good enough
    steps = round(sqrt(2 * (min_length - len(seed))))
    while len_after(steps) < min_length:
        steps += 1

    if len_after(steps - 1) > start:
        raise RuntimeError("Password is split")

    # Now we know the range that generates the password
    a = steps - 1
    b = a + steps

    # Generate until we have the needed range known
    gen = generate(seed, b)

    # Generate the password
    offset = start - len_after(steps - 1) - 1
    sub = gen[a:b][::-1]
    password = sub[offset : offset + length]
    return password


def solution2(filename: str):
    offset = 100_000_000_000_000
    seed, start, length = parse(filename)
    start += offset
    password = fast_password(seed, start, length)
    print("Part 2:", password)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code solution")
    parser.add_argument("--input", type=str, required=True, help="Input file name")
    args = parser.parse_args()
    input_file = args.input
    solution1(input_file)
    solution2(input_file)
