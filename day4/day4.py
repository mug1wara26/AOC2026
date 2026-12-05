from collections import Counter


def repeat_length(s, num_unique):
    for m in range(num_unique, len(s) + 1):
        e = False
        for i in range(len(s)):
            c = s[i]
            if c != "?":
                for j in range(i % m, len(s), m):
                    if s[j] != "?" and s[j] != c:
                        e = True
                        break
            if e:
                break
        if not e:
            return m
    return len(s)


data = open("./input").read().splitlines()
part1 = 0
for line in data:
    c = Counter(line)
    num_unique = len(c) - (1 if "?" in c else 0)

    if num_unique == 1 or num_unique == 0:
        part1 += 1
        continue

    part1 += repeat_length(line, num_unique)

print(f"Part 1: {part1}")
print(f"Part 2: {repeat_length(''.join(data), 6)}")
