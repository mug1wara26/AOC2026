data = list(map(list, open("input").read().splitlines()))


def get(x, y):
    if x < 0 or x >= len(data[0]) or y < 0 or y >= len(data):
        return "#"
    return data[y][x]


def opposite(direction):
    return (direction + 2) % 4


def total_cost():
    ret = 0
    for y in range(len(data)):
        for x in range(len(data[0])):
            ret += cost[get(x, y)] * (1 + x * 1000 + y)

    return ret


LEFT = 0
RIGHT = 2
UP = 1
DOWN = 3

directions = {
    LEFT: (set("-7J"), (-1, 0)),
    RIGHT: (set("-FL"), (1, 0)),
    UP: (set("|LJ"), (0, -1)),
    DOWN: (set("|F7"), (0, 1)),
}

cost = {
    ".": 0,
    "#": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


vertices = {
    (x, y) for y, row in enumerate(data) for x, tile in enumerate(row) if tile != "#"
}
filled = {(x, y): data[y][x] for x, y in vertices if data[y][x] != "."}
untouched = {(x, y): (set(), set()) for x, y in vertices if data[y][x] == "."}

parent = {p: p for p in vertices}
size = {p: 1 for p in vertices}


def find(p):
    if parent[p] != p:
        parent[p] = find(parent[p])
    return parent[p]


def join(a, b):
    a, b = find(a), find(b)

    if a == b:
        # Only return true when solved
        return size[a] == len(vertices)

    if size[a] < size[b]:
        a, b = b, a

    parent[b] = a
    size[a] += size[b]
    return True


for (x, y), trace in filled.items():
    for direction, (traces, (dx, dy)) in directions.items():
        if trace in traces and (x + dx, y + dy) in filled:
            join((x, y), (x + dx, y + dy))

for (x, y), (available, required) in untouched.items():
    for direction, (trace, (dx, dy)) in directions.items():
        neighbour = (x + dx, y + dy)
        tile = get(*neighbour)

        if tile == ".":
            available.add((direction, neighbour))
        elif tile in directions[opposite(direction)][0]:
            required.add((direction, neighbour))

for curr, (_, required) in untouched.items():
    for _, neighbour in required:
        join(curr, neighbour)


def remove_available_edge(curr, direction, neighbour):
    untouched[curr][0].remove((direction, neighbour))
    untouched[neighbour][0].remove((opposite(direction), curr))


def promote_to_required(curr, direction, neighbour):
    remove_available_edge(curr, direction, neighbour)
    untouched[curr][1].add((direction, neighbour))
    untouched[neighbour][1].add((opposite(direction), curr))
    join(curr, neighbour)


def solve(part2=False):
    changes = True
    while changes:
        changes = False
        solved = []
        for curr, (available, required) in untouched.items():
            x, y = curr
            if len(required) == 2:
                for direction, neighbour in list(available):
                    remove_available_edge(curr, direction, neighbour)
                    changes = True

            if len(required) + len(available) == 2:
                for direction, neighbour in list(available):
                    promote_to_required(curr, direction, neighbour)
                r = list(required)
                data[y][x] = (
                    directions[r.pop()[0]][0] & directions[r.pop()[0]][0]
                ).pop()
                solved.append(curr)
                changes = True

        for c in solved:
            del untouched[c]

        if part2 and not changes:
            for curr, (available, required) in untouched.items():
                root = find(curr)
                for direction, neighbour in list(available):
                    if find(neighbour) == root and size[root] < len(vertices):
                        remove_available_edge(curr, direction, neighbour)
                        changes = True


solve()
part1 = total_cost()

solve(part2=True)
print("\n".join(map(lambda x: "".join(x), data)))
print(f"Part 1: {part1}")
print(f"Part 2: {total_cost()}")
