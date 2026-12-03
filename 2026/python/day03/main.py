import collections
import sys
from bisect import bisect, bisect_right, bisect_left
from typing import TypedDict, List

from std import *


def parse_points(row):
    xs = []
    for x, char in enumerate(row):
        if char == "#":
            xs.append(x)
    return xs


def get_intervals(xs) -> TypedDict[int, List[int]]:
    intervals = collections.defaultdict(list)
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            v1, v2 = xs[i], xs[j]
            intervals[v2 - v1].append(v1)
    return intervals


def part1(input):
    intervals = {}
    squares = 0
    for y, row in enumerate(lines(input)):
        points = parse_points(row)
        iv = get_intervals(points)
        if not iv:
            continue
        intervals[y] = iv

        for size, starting_points in iv.items():
            y0 = y - size
            row0 = intervals.get(y0, {}).get(size, [])
            if not row0:
                continue
            for p2 in starting_points:
                if p2 in row0:
                    squares += 1

    return squares


def is_square_p(points, p0, p1):
    dx = p1[0] - p0[0]
    dy = p1[1] - p0[1]
    if dx == dy or dy < 0 or dx < -dy:
        return None
    p2 = (p1[0] - dy, p1[1] + dx)
    p3 = (p2[0] - dx, p2[1] - dy)
    if p1 in points and p2 in points and p3 in points:
        return tuple(sorted([p0, p1, p2, p3]))
    return None


def part2(input):
    points = list()
    ps = set()

    for y, row in enumerate(lines(input)):
        p_line = []
        for x in parse_points(row):
            ps.add((x, y))
            p_line.append(x)
        points.append(p_line)

    h = len(points)
    squares = 0

    for y0, xs in enumerate(points):
        for x0 in xs:
            # x0 - dy >= 0  ->  dy <= x0
            #                   dy = y1 - y0
            #                   y1 - y0 <= x0
            #                   y1 <= x0 + y0
            for y1 in range(y0, min(h, x0 + y0 + 1)):
                row = points[y1]
                for x1 in row:
                    dx = x1 - x0
                    if dx <= 0:
                        continue
                    dy = y1 - y0
                    if y1 + dx >= h or dy < 0:
                        continue

                    p2 = (x1 - dy, y1 + dx)
                    p3 = (x0 - dy, y0 + dx)
                    if p2 in ps and p3 in ps:
                        squares += 1

    return squares


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
