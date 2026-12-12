import heapq
import sys

from std import read

neighbours = [(-1, 0), (1, 0), (0, 1), (0, -1)]


def find_macro_paths(pos, entry, field, w, h, path_cost):
    queue = [(0, pos, entry)]

    inf = float("inf")

    cost_map = {}
    while queue:
        cost, pos, entry = heapq.heappop(queue)

        if pos[0] < 0 or pos[0] >= w or pos[1] < 0 or pos[1] >= h:
            continue

        room_id = field[pos[1]][pos[0]]
        for pd in neighbours:
            key = (entry, pd)
            n_cost = path_cost(room_id, key)
            if n_cost < 0:
                # no path that way
                continue

            np = (pos[0] + pd[0], pos[1] + pd[1])
            n_cost += cost
            n_entry = (-pd[0], -pd[1])
            if cost_map.get((np, n_entry), inf) < n_cost:
                continue
            cost_map[(np, n_entry)] = n_cost
            heapq.heappush(queue, (n_cost, np, n_entry))

    return cost_map


def find_all_paths(field, path_cost):
    cost = {}
    w, h = len(field[0]), len(field),
    direction = [(-1, 0), (0, -1), (1, 0), (0, 1)]
    entries = [(0, h // 2), (w // 2, 0), (w - 1, h // 2), (w // 2, h - 1)]
    exits = [(-1, h // 2), (w // 2, -1), (w, h // 2), (w // 2, h)]

    for i in range(4):
        cost_map = find_macro_paths(entries[i], direction[i], field, w, h, path_cost)
        for j in range(i + 1, 4):
            key = (exits[j], (-direction[j][0], -direction[j][1]))
            if key not in cost_map:
                continue
            cost[(direction[i], direction[j])] = cost_map[key]
            cost[(direction[j], direction[i])] = cost_map[key]

    return cost


def parse(input):
    rooms = {}
    for room in input.split("\n\n\n"):
        part = room.split("\n\n")
        name = part[0][6]
        recursive = [list(x) for x in part[1].splitlines()]
        mundane = [list(x) for x in part[2].splitlines()]

        cm = find_all_paths(mundane, lambda a, b: -1 if a == "#" else 1)
        rooms[name] = (recursive, mundane, cm)
    return rooms


def expand(field, rooms, rw, rh):
    w = len(field[0])
    h = len(field)

    tw = w * rw
    th = h * rh

    target = []
    for y in range(h):
        for ry in range(rh):
            line = []
            for x in range(w):
                room = rooms[field[y][x]]
                line += room.recursive[ry]
            target.append(line)

    # print("\n".join("".join(x) for x in target))
    return target, tw, th


def part1(input):
    rooms = parse(input)

    for level in range(9):
        next_level = {}
        for name, room in rooms.items():
            r2 = find_all_paths(room[0], lambda room_id, path_key: rooms[room_id][2].get(path_key, -1))
            next_level[name] = (room[0], room[1], r2)
        rooms = next_level

    cost_map = rooms["T"][2]
    return cost_map[((-1, 0), (1, 0))] - 1


def part2(input):
    return 0


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
