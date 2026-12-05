from collections import Counter

data = open("input").read().splitlines()

data = Counter(map(int, data))
data = [(data[i], i) for i in data]
data.sort()
print(data[-3][1] * data[-2][1] * data[-1][1])
print(data[0][1] * data[2][1] * data[1][1])
