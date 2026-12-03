#!/usr/bin/env python3

def part1(data: list[str]) -> int | str:
    s = 0
    H = len(data)
    W = len(data[0])
    for i, r in enumerate(data):
        for j, c in enumerate(r):
            if c == '#':
                size = 1
                while size + i < H and size + j < W:
                    if data[size + i][j] == '#' and data[size + i][size + j] == '#' and data[i][size + j] == '#':
                        s += 1
                    size += 1
    return s


def part2(data: list[str]) -> int | str:
    s = 0
    H = len(data)
    W = len(data[0])
    for i, r in enumerate(data):
        for j, c in enumerate(r):
            if c == '#':
                size = 1
                while size + i < H and size + j < W:
                    tilt = 0
                    while i + tilt + size < H and j - tilt >= 0:
                        if data[i + tilt][j + size] == '#' and data[i + tilt + size][j + size - tilt] == '#' and data[i + size][j - tilt] == '#':
                            s += 1
                        tilt += 1
                    size += 1
    return s


def read_input(filename: str = "input.txt") -> list[str]:
    with open(filename, encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]


if __name__ == "__main__":
    import sys

    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    data = read_input(filename)

    print("Advent of Code 2026 - Day 03")
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
