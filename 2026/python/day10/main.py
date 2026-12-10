import heapq
import sys

from std import *

neighbours = [(-1, 0), (1, 0), (0, 1), (0, -1)]


def djikstra(start, field):
    # cost, pos, block
    queue = [(0, start, "@")]
    visited = {}
    while queue:
        cost, pos, block = heapq.heappop(queue)
        if pos in visited:
            continue
        visited[pos] = cost

        if block == "S":
            return cost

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
    for region in regions:
        field = region.splitlines()
        robots = []
        for y, line in enumerate(field):
            for x, ch in enumerate(line):
                if ch == '@':
                    robots.append((x, y))

        sum = 0
        for robot in robots:
            cost = djikstra(robot, field)
            sum += cost
        prod *= sum

    return prod


def djikstra2(starts, distance, field):
    def at_goal(positions):
        for p in positions:
            if field[p[1]][p[0]] != "S":
                return False
        return True

    # cost, moves, pos
    queue = [(0, 0, tuple(starts))]
    visited = {tuple(starts): 0}
    while queue:
        cost, moves, positions = heapq.heappop(queue)
        moves = -moves
        if visited[positions] < moves:
            continue

        if at_goal(positions):
            return moves

        for pd in neighbours:
            n_pos = []
            move = False
            n_cost = 0
            for pos in positions:
                np = (pos[0] + pd[0], pos[1] + pd[1])
                ch = field[np[1]][np[0]]
                if ch == "#":
                    n_cost = max(n_cost, distance[pos])
                    n_pos.append(pos)
                    continue
                move = True
                n_pos.append(np)
                n_cost = max(n_cost, distance[np])

            if not move:
                continue

            n_pos = tuple(n_pos)
            n_moves = moves + 1
            if visited.get(n_pos, 100000) <= n_moves:
                continue
            visited[n_pos] = n_moves
            heapq.heappush(queue, (n_moves + n_cost, -n_moves, n_pos))
    return -1


def find_distance(shelters, field):
    dist = {}
    for s in shelters:
        queue = [(s, 0)]
        dist[s] = 0
        while queue:
            pos, cost = queue.pop(0)
            dist[pos] = cost
            for dx, dy in neighbours:
                np = pos[0] + dx, pos[1] + dy
                if field[np[1]][np[0]] in ['.', '@']:
                    if np in dist:
                        continue
                    dist[np] = cost + 1
                    queue.append((np, cost + 1))
    return dist


def part2(input):
    regions = input.split("\n\n")

    prod = 1
    for region in regions:
        field = region.splitlines()
        robots = []
        shelters = []
        for y, line in enumerate(field):
            for x, ch in enumerate(line):
                if ch == '@':
                    robots.append((x, y))
                if ch == 'S':
                    shelters.append((x, y))

        distance = find_distance(shelters, field)
        prod *= djikstra2(robots, distance, field)

    return prod


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
