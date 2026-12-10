import heapq
import sys

from std import *

neighbours = [(-1, 0), (1, 0), (0, 1), (0,-1)]

def djikstra(start, field):
    # cost, pos
    queue = [(0, start, "@")]
    visited = {}
    while queue:
        cost, pos, block = heapq.heappop(queue)
        if pos in visited:
            if visited[pos] > cost:
                visited[pos] = cost
        else:
            visited[pos] = cost

        if block == "S":
            return visited[pos]

        for pd in neighbours:
            np = (pos[0] + pd[0], pos[1] + pd[1])
            ch = field[np[1]][np[0]]
            if ch == "#":
                continue
            nc = cost + 1
            heapq.heappush(queue, (nc, np, ch))

    return -1


def part1(input):
    regions = input.split("\n\n")

    prod = 1
    for r, region in enumerate(regions):
        print("Region", region)
        field = region.splitlines()
        robots = []
        for y, line in enumerate(field):
            for x, ch in enumerate(line):
                if ch == '@':
                    robots.append((x,y))

        sum = 1
        for robot in robots:
            print(robot)
            cost = djikstra(robot, field)
            sum += cost
        prod += r * sum

    return prod


def part2(input):
    return 0


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
