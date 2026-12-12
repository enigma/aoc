import sys

from collections import defaultdict
from itertools import pairwise
from math import inf


def part1(text):
    acc = 2026
    for line in text.strip().splitlines():
        _, body = line.split(' = ')
        acc = eval(f'{body} else acc' if ' if ' in body else body)
    return acc


def part2(text):
    ranges = [(-inf, inf, 1)]
    for line in text.strip().splitlines():
        _, body = line.split(' = ')
        expr, _, cond = body.partition(' if ')
        # new_acc = m * acc + q
        match expr.split():
            case [_, '+', x]:
                m, q = 1, int(x)
            case [x, '-', _]:
                m, q = -1, int(x)
            case _:
                raise ValueError('impossible', expr)

        domains = [(-inf, inf, m, q)]
        match cond.split():
            case [_, op, k]:
                left, right, cut = (m, q), (1, 0), int(k)
                if op == '>':
                    left, right, cut = right, left, cut + 1
                domains = [(-inf, cut, *left), (cut, inf, *right)]

        deltas = defaultdict(int)
        for lo_r, hi_r, count in ranges:
            for lo_d, hi_d, m, q in domains:
                lo, hi = max(lo_r, lo_d), min(hi_r, hi_d)
                if lo > hi:
                    continue
                if m == 1:
                    lo, hi = lo + q, hi + q
                else:
                    lo, hi = q - hi + 1, q - lo + 1
                deltas[lo] += count
                deltas[hi] -= count

        ranges, count = [], 0
        for lo, hi in pairwise(sorted(x for x in deltas if deltas[x])):
            if count := count + deltas[lo]:
                ranges.append((lo, hi, count))

    return next((c for lo, hi, c in ranges if lo <= 2026 < hi), 0)


inputs = open(sys.argv[-1]).read()

print(p1 := part1(inputs))
print(p2 := part2(inputs))

# assert (p1, p2) == (8326563, 133540831879376)
