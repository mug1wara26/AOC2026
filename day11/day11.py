data = open("russel").read().splitlines()

LT = "<"
GT = ">"
PLUS = "+"
MINUS = "-"


def eval_line(acc, tokens, inverse_op=False):
    if len(tokens) > 5:
        if tokens[7] == LT and acc >= int(tokens[8]):
            return acc
        if tokens[7] == GT and acc <= int(tokens[8]):
            return acc

    if tokens[3] == PLUS:
        return acc + int(tokens[4]) * (-1 if inverse_op else 1)
    if tokens[3] == MINUS:
        return int(tokens[2]) - acc

    return acc


acc = 2026
for line in data:
    acc = eval_line(acc, line.split())

print(f"Part 1: {acc}")

intervals = [(2026, 2026)]

for i, line in enumerate(data[::-1]):
    tokens = line.split()

    new_intervals = []
    for lb, ub in intervals:
        new_lb = eval_line(lb, tokens[:5], inverse_op=True)
        new_ub = eval_line(ub, tokens[:5], inverse_op=True)

        if tokens[3] == MINUS:
            new_lb, new_ub = new_ub, new_lb

        if len(tokens) > 5:
            operand = int(tokens[-1])
            if tokens[7] == LT:
                if new_lb < operand:
                    new_intervals.append((new_lb, min(operand - 1, new_ub)))
                if operand <= ub:
                    new_intervals.append((max(lb, operand), ub))
            if tokens[7] == GT:
                if new_ub > operand:
                    new_intervals.append((max(new_lb, operand + 1), new_ub))
                if operand >= lb:
                    new_intervals.append((lb, min(operand, ub)))
        else:
            new_intervals.append((new_lb, new_ub))

    # Merge intervals
    intervals = new_intervals
    intervals.sort()
    new_intervals = [intervals[0]]
    for i in range(1, len(intervals)):
        if new_intervals[-1][1] + 1 >= intervals[i][0]:
            new_intervals[-1] = (intervals[i - 1][0], intervals[i][1])
        else:
            new_intervals.append(intervals[i])

    intervals = new_intervals

print(f"Part 2: {sum(map(lambda x: x[1] - x[0] + 1, intervals))}")
