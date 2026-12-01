import sys
import collections
import math

from std import *


def part1(input):
    count = collections.defaultdict(int)
    for line in input.strip().split("\n"):
        count[int(line)] += 1
    ordered, _ = list(zip(*sorted(count.items(), key=lambda x:x[1], reverse=True)))
    return math.prod(ordered[:3])


def part2(input):
    count = collections.defaultdict(int)
    for line in input.strip().split("\n"):
        count[int(line)] += 1
    ordered, _ = list(zip(*sorted(count.items(), key=lambda x:x[1], reverse=False)))
    return math.prod(ordered[:3])


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
