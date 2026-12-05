from collections import Counter

chars = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def get_dist_to_next(c, n):
    if c == n:
        return 6

    return (chars[n] - chars[c]) % 6


curr = "r"
total = 0
for c in open("input").read().strip():
    total += get_dist_to_next(curr, c)
    curr = c

print("Part 1: " + str(total))

counts = Counter(open("input").read().strip())

curr = "r"
total = counts["r"] * 6
for c in "vbgyo":
    if counts[c] != 0:
        total += (counts[c] - 1) * 6 + get_dist_to_next(curr, c)
        curr = c

print("Part 2: " + str(total))
