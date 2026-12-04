import sys
from collections import Counter


def part1(ns):
    order = "roygbv"
    cur = "r"
    total = 0
    lo = len(order)
    for n in ns:
        i = order.index(n)
        p = order.index(cur)
        while i <= p:
            i += lo
        steps = i - p
        total += steps
        cur = n
    return total


def part2(ns):
    order = "roygbv"
    lo = len(order)
    cnt = Counter(ns)
    cur = "r"
    total = 0
    for _ in ns:
        best_n, best_steps = _, 0
        p = order.index(cur)
        for t in order:
            if cnt[t] <= 0:
                continue
            i = order.index(t)
            while i <= p:
                i += lo
            steps = i - p
            if steps > best_steps:
                best_n, best_steps = t, steps
        cnt[best_n] -= 1
        cur = best_n
        total += best_steps
    return total


lines = open(sys.argv[-1]).read().strip()

print(p1 := part1(lines))
print(p2 := part2(lines))
