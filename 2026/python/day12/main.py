import heapq
import sys

from std import *

neighbours = [(-1, 0), (1, 0), (0, 1), (0, -1)]


def find_paths(pos, field, w, h, ):
    queue = [(0, pos)]
    cost_map = {}
    while queue:
        cost, pos = heapq.heappop(queue)
        if pos in cost_map:
            continue
        cost_map[pos] = cost

        for pd in neighbours:
            np = (pos[0] + pd[0], pos[1] + pd[1])
            if np[0] < 0 or np[0] >= w or np[1] < 0 or np[1] >= h:
                continue
            ch = field[np[1]][np[0]]
            if ch == "#":
                continue
            heapq.heappush(queue, (cost + 1, np))
    return cost_map


class Room:
    def __init__(self, name, recursive, mundane):
        self.name = name
        self.recursive = recursive
        self.mundane = mundane
        self.w = w = len(recursive[0])
        self.h = h = len(recursive)

        entry_name = [(-1, 0), (0, -1), (1, 0), (0, 1)]
        entries = [(0, h // 2), (w // 2, 0), (w - 1, h // 2), (w // 2, h - 1)]
        for i in range(4):
            cm = find_paths(entries[i], mundane, w, h)
            for j in range(4):
                if i == j:
                    return
                # todo: store the paths from the entry points

    def __repr__(self) -> str:
        return self.__str__()

    def __str__(self) -> str:
        return f"{{Room {self.name}}}"


def parse(input):
    rooms = {}
    for room in input.split("\n\n\n"):
        part = room.split("\n\n")
        name = part[0][6]
        recursive = [list(x) for x in part[1].splitlines()]
        mundane = [list(x) for x in part[2].splitlines()]
        rooms[name] = Room(name, recursive, mundane)
    return rooms


def part1(input):
    rooms = parse(input)
    print(rooms)
    return 0


def part2(input):
    return 0


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
