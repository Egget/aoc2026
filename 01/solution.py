#!/usr/bin/env python3

from collections import Counter
from functools import reduce
from operator import mul

def part1(data: list[str]) -> int | str:
    return reduce(mul, map(lambda e: e[0], Counter(map(int, data)).most_common(3)))


def part2(data: list[str]) -> int | str:
    return reduce(mul, map(lambda e: e[0], sorted(Counter(map(int, data)).items(), key=lambda e: e[1])[0:3]))


def read_input(filename: str = "input.txt") -> list[str]:
    with open(filename, encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]


if __name__ == "__main__":
    import sys

    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    data = read_input(filename)

    print("Advent of Code 2026 - Day 01")
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
