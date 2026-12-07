from dataclasses import dataclass
from abc import ABC


@dataclass
class Fact(ABC):
    name: str


@dataclass
class ExactFact(Fact):
    location: tuple[int, int]


@dataclass
class OffsetFact(Fact):
    offset: tuple[int, int]
    offset_from: str


@dataclass
class BetweenFact(Fact):
    between: tuple[str, str]


def parse_line(line: str) -> Fact:
    split_line = line.split()
    a = split_line[0]
    if split_line[2] == "at":
        loc = map(int, split_line[3].split(","))
        return ExactFact(a, (next(loc), next(loc)))
    if split_line[2] == "between":
        return BetweenFact(a, (split_line[3], split_line[5]))
    offset = map(int, split_line[2].split(","))
    return OffsetFact(a, (next(offset), next(offset)), split_line[4])


def between(coord1, coord2):
    return ((coord1[0] + coord2[0]) // 2, (coord1[1] + coord2[1]) // 2)


def solve(name: str, facts: dict[str, Fact]) -> ExactFact | None:
    if name not in facts:
        return None
    fact = facts[name]
    match fact:
        case ExactFact():
            return fact
        case BetweenFact(between=(a, b)):
            a_fact = solve(a, facts)
            b_fact = solve(b, facts)
            if a_fact is None or b_fact is None:
                return None
            ret = ExactFact(name, between(a_fact.location, b_fact.location))
            facts[name] = ret
            return ret
        case OffsetFact(offset=(dx, dy), offset_from=a):
            a_fact = solve(a, facts)
            if a_fact is None:
                return None
            ret = ExactFact(name, (a_fact.location[0] + dx, a_fact.location[1] + dy))
            facts[name] = ret
            return ret
        case _:
            return None


data = open("input").readlines()
h = {}
for line in data:
    fact = parse_line(line)
    h[fact.name] = fact

for name in h:
    solve(name, h)

print(h["SHOVEL"])
