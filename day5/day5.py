def parse(s):
    s = s[1:-1]
    if s == "bksp":
        return lambda x: x // 10
    if s == "oct":
        return lambda x: int(oct(x)[2:])
    if s[0] == "*":
        return lambda x: x * int(s[1])
    if s[0] == "/":
        return lambda x: x // int(s[1])
    if len(s) == 1:
        return lambda x: x * 10 + int(s)
    return lambda x: int("".join([s[3] if i == s[0] else i for i in str(x)]))


data = open("input").read().split()
buttons = [parse(i) for i in data]


def apply_all_buttons(x):
    return filter(lambda x: x < 10000, map(lambda b: b(x), buttons))


queue = set([0])
seen = set()
count = 0
while queue:
    new_nums = set()
    for n in queue:
        if n not in seen:
            new_nums.update(apply_all_buttons(n))
            seen.add(n)
    queue = new_nums - seen
    if count == 3:
        print(f"Part 1: {sum(seen)}")
    count += 1

print(f"Part 2: {sum(seen)}")
