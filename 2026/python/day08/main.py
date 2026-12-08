import sys

from std import *


def parse(input):
    lines = input.split("\n")
    seed = lines[0].split(" ")
    start = lines[1].split(" ")
    length = lines[2].split(" ")
    return seed[1], int(start[2]), int(length[2])


def forward(seed, p_start, p_length):
    n = 1
    while len(seed) >= p_start+p_length or n > 100:
        add = seed[n+n:n:-1]
        seed += add
    return seed[p_start:p_start+p_length]

def part1(input):
    seed, start, length = parse(input)
    print(seed, start, length)
    return 0


def part2(input):
    return 0


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
