import sys


def parse(s):
    return set(
        (y, x)
        for y, row in enumerate(s.splitlines())
        for x, el in enumerate(row)
        if el == "#"
    )


def is_square(sp, p1, p2):
    y1, x1 = p1
    y2, x2 = p2
    dy = y2 - y1
    dx = x2 - x1
    p3 = y1 + dx, x1 - dy
    p4 = y2 + dx, x2 - dy
    return p3 in sp and p4 in sp and len(set([p1, p2, p3, p4])) == 4


def part1(spoints):
    points = sorted(spoints)
    return sum(
        is_square(spoints, p1, p2)
        for i, p1 in enumerate(points)
        for p2 in points[i + 1:]
        if p1[0] == p2[0]
    )


def part2(spoints):
    points = sorted(spoints)
    return sum(
        is_square(spoints, p1, p2)
        for i, p1 in enumerate(points)
        for p2 in points[i + 1:]
        if p1[1] < p2[1]
    )


ns = open(sys.argv[-1]).read().strip()

inputs = parse(ns)

print(part1(inputs))
print(part2(inputs))
