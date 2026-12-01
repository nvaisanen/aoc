import argparse
from collections import defaultdict


def solution(filename: str):
    with open(filename, "r") as f:
        lines = f.read().splitlines()
        nums = defaultdict(int)
        for line in lines:
            num = int(line.strip())
            nums[num] += 1

        nums = sorted((count, num) for num, count in nums.items())
        print("Part 1: ", nums[-1][1] * nums[-2][1] * nums[-3][1])
        print("Part 2: ", nums[0][1] * nums[1][1] * nums[2][1])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code solution")
    parser.add_argument("--input", type=str, required=True, help="Input file name")
    args = parser.parse_args()
    input_file = args.input
    solution(input_file)
