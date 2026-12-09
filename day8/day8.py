from math import ceil

data = list(map(str.split, open("input").read().splitlines()))
seed = data[0][-1]
password_start = int(data[1][-1])
password_length = int(data[2][-1])


def get(seed, x):
    if x <= len(seed):
        return seed[x - 1]

    x = x - len(seed)
    n = ceil(((8 * x + 1) ** 0.5 - 1) / 2)
    nth_triangular = n * (n + 1) // 2
    position = nth_triangular - x + n

    return get(seed, position)


print(
    "Part 1: "
    + "".join(
        get(seed, i) for i in range(password_start, password_start + password_length)
    )
)

password_start += 100000000000000
print(
    "Part 2: "
    + "".join(
        get(seed, i) for i in range(password_start, password_start + password_length)
    )
)
