data = list(map(list, open("input").read().splitlines()))


def get(x, y):
    if x < 0 or x >= len(data[0]) or y < 0 or y >= len(data):
        return "#"
    return data[y][x]


def opposite(direction):
    return (direction + 2) % 4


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

updated = set()

for y in range(len(data)):
    for x in range(len(data[0])):
        if tile := data[y][x] == ".":
            updated.add((x, y))
part1 = 0
untouched = updated.copy()

while updated:
    new_updated = set()
    for x, y in updated:
        if get(x, y) != ".":
            continue
        actual = []
        potential = []
        potential_neighbours = set()

        for direction in directions:
            opposite_trace = directions[opposite(direction)][0]
            trace, (dx, dy) = directions[direction]
            tile = get(x + dx, y + dy)
            if tile in opposite_trace:
                actual.append(trace)
            if tile == ".":
                potential.append(trace)
                potential_neighbours.add((x + dx, y + dy))

        traces = None
        if len(actual) == 2:
            traces = actual

        if len(actual) + len(potential) == 2:
            traces = actual + potential

        if traces is not None:
            new_updated.update(potential_neighbours)
            untouched.remove((x, y))
            data[y][x] = traces[0].intersection(traces[1]).pop()

    updated = new_updated

part1 = 0
for y in range(len(data)):
    for x in range(len(data[0])):
        part1 += cost[get(x, y)] * (1 + x * 1000 + y)

print("\n".join(map(lambda x: "".join(x), data)))
print(f"Part 1: {part1}")

# For each component
# Pick a random starting vertex that is connected to the outside
# Get all possible connections for that vertex based on its neighbours
# Guess a random connection
# Flood fill through guessed vertices
# If flood fill does not lead to a vertex outside the graph or a ., then guess another
# If all guesses fail, backtrack
# If guess works, then go to connecting vertex that needs a guess, if connecting vertex is also filled, then pick a random starting vertex that is connected to the outside

components: list[set] = []
while untouched:
    x, y = untouched.pop()
    print(x, y)
