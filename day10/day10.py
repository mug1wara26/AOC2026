import heapq
from typing import Iterable

data = open("input").read()
regions = list(map(str.splitlines, data.split("\n\n")))


def get(region, x, y):
    return (
        "#"
        if x < 0 or x >= len(region[0]) or y < 0 or y >= len(region)
        else region[y][x]
    )


def get_neighbours(region, x, y, include_self=False) -> list[tuple[int, int]]:
    dx, dy = 1, 0
    neighbours = []
    for _ in range(4):
        neighbour_coords = (x + dx, y + dy)
        tile = get(region, *neighbour_coords)
        if tile == "#":
            if include_self:
                neighbours.append((x, y))
        else:
            neighbours.append(neighbour_coords)
        dx, dy = -dy, dx

    return neighbours


def get_dists(
    region, q: set[tuple[int, int]], dist: dict[tuple[int, int], int], length: int = 0
):
    if not q:
        return dist
    new_q = set()
    for x, y in q:
        dist[(x, y)] = length
        for coords in get_neighbours(region, x, y):
            if coords not in dist:
                new_q.add(coords)

    return get_dists(region, new_q, dist, length + 1)


def heuristic(
    positions: tuple[tuple[int, int], ...], dists: list[dict[tuple[int, int], int]]
):
    return max(dist[position] for position, dist in zip(positions, dists))


def solve_part2(
    region,
    starts: tuple[tuple[int, int], ...],
    ends: tuple[tuple[int, int], ...],
    dists: list[dict[tuple[int, int], int]],
):
    q = [(heuristic(starts, dists), 0, starts)]
    best = {starts: 0}

    while q:
        _, s, positions = heapq.heappop(q)

        if s != best[positions]:
            continue

        if positions == ends:
            return -s

        next_positions: Iterable[tuple[tuple[int, int], ...]] = zip(
            *map(lambda x: get_neighbours(region, *x, include_self=True), positions)
        )

        s -= 1
        for next_position in next_positions:
            if next_position in best and s <= best[next_position]:
                continue

            best[next_position] = s
            heapq.heappush(q, (-s + heuristic(next_position, dists), s, next_position))

    return -1


starts = list(
    map(
        lambda region: tuple((i, 1) for i, c in enumerate(region[1]) if c == "@"),
        regions,
    )
)
ends = list(
    map(
        lambda region: tuple(
            (i, len(region) - 2) for i, c in enumerate(region[-2]) if c == "S"
        ),
        regions,
    )
)

part1 = 1
part2 = 1
for i, region in enumerate(regions):
    instructions = 0
    dists = []
    for start, end in zip(starts[i], ends[i]):
        dist = {}
        dists.append(dist)
        get_dists(region, set([end]), dist)
        instructions += dist[start]

    part1 *= instructions
    part2 *= solve_part2(region, starts[i], ends[i], dists)


print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
