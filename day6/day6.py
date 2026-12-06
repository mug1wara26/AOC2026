from collections import defaultdict
import time


def parse_line(s):
    r = s.split("-")
    r[1] = r[1].split(",")
    return r


def bfs_step(seen: set[str], q: set[str]):
    seen.update(q)

    new_q = set()
    for v in q:
        for u in h[v]:
            if u not in seen:
                new_q.add(u)

    return new_q


def bfs(sources: list[str]) -> list[dict[str, int]]:
    c = [[set(), set([i]), 0] for i in sources]
    dists = [{i: 0} for i in sources]
    while all(i[1] for i in c):
        for i in range(len(c)):
            c[i][1] = bfs_step(c[i][0], c[i][1])
            c[i][2] += 1
            for v in c[i][1]:
                dists[i][v] = c[i][2]

    return dists


data = open("input").readlines()

h = defaultdict(list)

for line in data:
    u, v = parse_line(line.strip())
    h[u].extend(v)
    for w in v:
        h[w].append(u)

# Find corners
corners = []
for v in h:
    if len(h[v]) == 2:
        corners.append(v)

# Get distances from all corners
d = bfs(corners)
# Pick a random corner
a = d[0]
length = max(a.values()) // 2
b, c = [
    d[corners.index(i)] for i in a if a[i] == length and i in corners
]  # adjacent corners to a, discard the other corner

# Part 1 solution, find the point that is 40 units away from the 3 corners
for i in a:
    if length == a[i] == b[i] == c[i]:
        print(f"Part 1: {i}")
        break

coord_1 = (47, 30)
coord_2 = (29, 59)
# d1 represents the perpendicular distance from point 1 to the line formed by corners a and b
# d2 represents the perpendicular distance from point 1 to the line formed by corners a and c
d1, d2 = (a["1"] + b["1"] - length) // 2, (a["1"] + c["1"] - length) // 2
# likewise d3 and d4 represent similar things, but for point 2
d3, d4 = (a["2"] + b["2"] - length) // 2, (a["2"] + c["2"] - length) // 2

# Figure out if these distances are for the x axis or the y axis, by checking the difference between them.
flip = False
if abs(coord_1[0] - coord_2[0]) == abs(d4 - d2):
    flip = True
    d1, d2 = d2, d1
    d3, d4 = d4, d3

# Find the actual coordinate of corner a, it is either to the left or the right of both points.
x = coord_1[0] + d1 if coord_1[0] + d1 == coord_2[0] + d3 else coord_1[0] - d1
y = coord_1[1] + d2 if coord_1[1] + d2 == coord_2[1] + d4 else coord_1[1] - d2

target = "2026"
# Find distances to target
d1, d2 = (a[target] + b[target] - length) // 2, (a[target] + c[target] - length) // 2
if flip:
    d1, d2 = d2, d1

# Calculate actual coords of the point, by its offset from the corner
x1 = x + d1 if x < coord_1[0] else x - d1
y1 = y + d2 if y < coord_1[1] else y - d2

print(f"Part 2: {x1},{y1}")
