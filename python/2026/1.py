import sys
from collections import Counter
from functools import reduce


def parse(i):
    return list(map(int, i.split()))


def part1(ns):
    return reduce(int.__mul__, [i for i, _ in Counter(ns).most_common(3)])


def part2(ns):
    return reduce(int.__mul__, [i for i, _ in Counter(ns).most_common()[-3:]])


lines = open(sys.argv[-1]).read().strip()

ns = list(parse(lines))
print(part1(ns))
print(part2(ns))
