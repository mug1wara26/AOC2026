m = open("./input").read().splitlines()
l = len(m)

part1 = 0
part2 = 0

pairs = set()

for r, row in enumerate(m):
    for c, cell in enumerate(m[r]):
        if m[r][c] == "#":
            for i in range(r, l):
                for j in range(c + 1, l):
                    if m[i][j] == "#":
                        pairs.add(((c, r), (j, i)))

# print(pairs)
for (x1, y1), (x2, y2) in pairs:
    d = (x2 - x1, y2 - y1)
    r = (-d[1], d[0])
    # print( ((x1, y1), (x2, y2)), ((x1 + r[0], y1 + r[1]), (x1 + r[0] + d[0], y1 + r[1] + d[1])),)
    if ((x1 + r[0], y1 + r[1]), (x1 + r[0] + d[0], y1 + r[1] + d[1])) in pairs:
        part2 += 1
        if d[1] == 0:
            part1 += 1

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
