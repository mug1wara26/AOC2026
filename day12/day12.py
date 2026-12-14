from collections import defaultdict
from functools import cache
import heapq


data = open("input").read().split("\n\n\n")

LEFT = 0
UP = 1
RIGHT = 2
DOWN = 3
inf = float("inf")
deltas = {LEFT: (-1, 0), UP: (0, -1), RIGHT: (1, 0), DOWN: (0, 1)}


def opposite(d):
    return (d + 2) % 4


def travel(x, y, d):
    dx, dy = deltas[d]

    return x + dx, y + dy


def in_bounds(maze, x, y):
    return x >= 0 and x < len(maze) and y >= 0 and y < len(maze)


def get(maze, x, y):
    return maze[y][x] if in_bounds(maze, x, y) else "#"


def get_neighbours(maze, x, y):
    dx, dy = 1, 0
    neighbours = []
    for _ in range(4):
        neighbours.append((x + dx, y + dy))
        dx, dy = -dy, dx

    return filter(lambda c: get(maze, c[0], c[1]) == ".", neighbours)


def get_middles(length):
    mid = length // 2
    return [(0, mid), (mid, 0), (length - 1, mid), (mid, length - 1)]


def dijkstra(g, source):
    d = {}
    d[source] = 0
    q = [(0, source)]
    heapq.heapify(q)

    while q:
        _, v = heapq.heappop(q)
        for w, u in g[v]:
            if d[v] + w < d.get(u, inf):
                d[u] = d[v] + w
                heapq.heappush(q, (d[u], u))

    return d


def parse_mundane(maze):
    g = defaultdict(list)
    for y in range(len(maze)):
        for x in range(len(maze)):
            if maze[y][x] == ".":
                g[(x, y)].extend(map(lambda z: (1, z), get_neighbours(maze, x, y)))

    return g


def solve_mundane(maze):
    entrances = get_middles(len(maze))

    d: dict[tuple[int, int], float] = {}
    g = parse_mundane(maze)
    for i in range(4):
        targets = set()
        for j in range(4):
            if j != i:
                targets.add(entrances[j])

        dists = dijkstra(g, entrances[i])
        for j in range(4):
            if j != i:
                d[(i, j)] = dists.get(entrances[j], inf)

    return d


@cache
def solve(name, depth) -> dict[tuple[int, int], float]:
    if depth == 0:
        return solve_mundane(mundane_rooms[name])
    room = recursive_rooms[name]
    child_tables: dict[tuple[int, int], dict[tuple[int, int], float]] = {}
    for y in range(len(room)):
        for x in range(len(room)):
            child_tables[(x, y)] = solve(room[y][x], depth - 1)

    g = defaultdict(list)

    for (x, y), table in child_tables.items():
        for i in range(4):
            for j in range(4):
                if i != j and table[(i, j)] != inf:
                    g[(x, y, i)].append((table[(i, j)], (x, y, j)))

            new_x, new_y = travel(x, y, i)
            if in_bounds(room, new_x, new_y):
                g[(x, y, i)].append((1, (new_x, new_y, opposite(i))))

    d = {}
    entrances = get_middles(len(room))
    for i, (x, y) in enumerate(entrances):
        dists = dijkstra(g, (x, y, i))
        for j in range(4):
            if i != j:
                x2, y2 = entrances[j]
                d[(i, j)] = dists.get((x2, y2, j), inf)

    return d


mundane_rooms = {}
recursive_rooms = {}

for room in data:
    s = room.split("\n\n")
    name = s[0][6]
    recursive_rooms[name] = s[1].splitlines()
    mundane_rooms[name] = s[2].splitlines()

print(solve("T", 9)[(LEFT, RIGHT)])
