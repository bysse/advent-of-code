import sys
from math import sqrt

from std import *


def tri(n):
    return n * (n + 1) // 2


def irt(x):
    return int((sqrt(1+8*x)-1)/2)


def parse(input):
    lines = input.split("\n")
    seed = lines[0].split(" ")
    start = lines[1].split(" ")
    length = lines[2].split(" ")
    return seed[1], int(start[2]), int(length[2])


def forward(seed, p_start, p_length):
    n = 1
    while len(seed) < p_start + p_length and n < 100:
        i0 = n - 1
        i1 = n - 1 + n
        add = seed[i0:i1][::-1]
        n += 1
        seed += add
    return seed[p_start - 1:p_start + p_length - 1]


def forward_all(seed, p_start, p_length):
    n = 1
    while len(seed) < p_start + p_length and n < 100:
        i0 = n - 1
        i1 = n - 1 + n
        add = seed[i0:i1][::-1]
        n += 1
        seed += add
    return seed


def find_chunk(offset, index):
    index -= offset
    if index < 0:
        return 0

    start = irt(index)
    if tri(start) > index:
        while tri(start) >= index:
            start -= 1
        return start

    while tri(start) < index:
        start += 1
    return start - 1


def trace_index(offset, index):
    for _ in range(500):
        iter0 = find_chunk(offset, index)
        iter1 = iter0 + 1

        seq0 = offset + tri(iter0)
        seq1 = offset + tri(iter1)
        delta = seq1 - (index - 1)

        if delta < 0:
            raise Exception("Negative delta")

        index = iter0 + delta
        if index < offset:
            return index - 1

    return -1


def part1(input):
    seed, start, length = parse(input)
    pw = forward(seed, start, length)
    return pw


def part2(input):
    seed, start, length = parse(input)
    offset = len(seed)
    start += 100000000000000

    result = ""
    for i in range(length):
        index = trace_index(offset, start + i)
        result += seed[index]

    return result


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
