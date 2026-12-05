m = open("./input").read().splitlines()
l = len(m)
total = 0

for r, row in enumerate(m):
    for c1, cell1 in enumerate(m[r]):
        if cell1 == "#":
            for i in range(min(l - r, l - c1) - 1):
                c2 = i + c1 + 1
                d = i + 1
                if "#" == m[r][c2] == m[r + d][c1] == m[r + d][c2]:
                    total += 1

print(f"Part 1: {total}")


def get(r, c):
    if c < 0 or c >= l or r < 0 or r >= l:
        return "."
    return m[r][c]


def is_rotated_square(r, c, length, rotation):
    r2, c2 = r + rotation, c + length - rotation
    r3, c3 = r2 + length - rotation, c2 - rotation
    r4, c4 = r3 - rotation, c3 - length + rotation

    return "#" == get(r, c) == get(r2, c2) == get(r3, c3) == get(r4, c4)


total = 0

for r, row in enumerate(m):
    for c, cell in enumerate(m[r]):
        if cell == "#":
            for i in range(l):
                for j in range(i + 1):
                    if is_rotated_square(r, c, i + 1, j):
                        total += 1

print(f"Part 2: {total}")
