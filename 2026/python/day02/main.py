import collections
import sys

from std import *

index = {k:i for (i, k) in enumerate("roygbv")}

def part1(input):
    length, position = 0, 0
    for op in input:
        n = index[op]
        if n <= position:
            n += 6
        length += n - position
        position = n % 6
    return length


def calc_dist(a, b):
    d = index[a] - index[b]
    if d <= 0:
        return d + 6
    return d


def part2(input):
    count = collections.defaultdict(int)
    for i in input:
        count[i] += 1
    keys = set(count.keys())

    def find_best(a, items):
        mi = None
        md = 0
        for i in items:
            id = calc_dist(a, i)
            if id > md:
                md = id
                mi = i
        return mi, md

    dist = 0
    a = 'r'
    for i in range(len(keys)):
        b, d = find_best(a, keys)
        keys.remove(b)
        dist += d + 6 * (count[b]-1)
        a = b

    return dist

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
