import argparse


def min_instructions(barcode: str) -> int:
    positions = []
    for i, c in enumerate(barcode):
        if c != "?":
            positions.append((i, c))

    if len(positions) == 0:
        return 1

    # Loop of possible instruction counts
    for mod in range(1, len(barcode)):
        ok = True
        template = [""] * mod
        for i, c in positions:
            # Instruction count tells the position in the template
            rem = i % mod
            prev = template[rem]

            # Check for conflicts
            if prev != "" and prev != c:
                ok = False
                break

            template[rem] = c

        if ok:
            return mod

    return len(barcode)


def solution1(filename: str):
    count = 0
    with open(filename, "r") as f:
        for line in f:
            count += min_instructions(line.strip())

    print("Part 1: ", count)


def solution2(filename: str):
    with open(filename, "r") as f:
        lines = [line.strip() for line in f]
        barcode = "".join(lines)

    print("Part 2: ", min_instructions(barcode))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code solution")
    parser.add_argument("--input", type=str, required=True, help="Input file name")
    args = parser.parse_args()
    input_file = args.input
    solution1(input_file)
    solution2(input_file)
