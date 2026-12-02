#!/usr/bin/env python3

from collections import Counter

colors = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def part1(data: list[str]) -> int | str:
    program = data[0]
    d = 0
    for i in program:
        if colors[i] <= d%6:
            d += 6 - (d%6 - colors[i])
        else:
            d += colors[i] - d%6
    return d


def part2(data: list[str]) -> int | str:
    program = Counter(data[0])
    d = 0
    for i in sorted(program.keys(), key=lambda i: (colors[i] - 1) % 6, reverse=True):
        if colors[i] <= d%6:
            d += 6 - (d%6 - colors[i])
        else:
            d += colors[i] - d%6
        d += (program[i]-1)*6
    return d


def read_input(filename: str = "input.txt") -> list[str]:
    with open(filename, encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]


if __name__ == "__main__":
    import sys

    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    data = read_input(filename)

    print("Advent of Code 2026 - Day 02")
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
