import sys
from collections import defaultdict


def parse(inputs):
    grid = defaultdict(set)
    for line in inputs.splitlines():
        src, rst = line.split('-')
        for dst in rst.split(','):
            src, dst = int(src), int(dst)
            grid[src].add(dst)
            grid[dst].add(src)
    return grid


def find_grid(graph, corner, fringe):
    side = int(len(graph)**.5)
    grid = [[None] * side for _ in range(side)]
    v2pos = {}

    def unused_neigh(x):
        return {i for i in x if v2pos.get(i) is None}

    def place(v, y, x):
        v2pos[v] = (y, x)
        grid[y][x] = v

    for v, y, x in zip([corner, *fringe], [0, 0, 1], [0, 1, 0]):
        place(v, y, x)

    for x in range(1, side):
        for y in range(side):
            if grid[y][x] is not None:
                continue

            if grid[y][x - 1] is None:
                place(unused_neigh(graph[grid[y - 1][x - 1]]).pop(), y, x - 1)

            missing = unused_neigh(graph[grid[y][x - 1]])
            if y:
                missing &= unused_neigh(graph[grid[y - 1][x]])
            place(missing.pop(), y, x)
    return grid, v2pos


def find_grids(graph):
    for k, vs in graph.items():
        if len(vs) < 3:
            yield find_grid(graph, k, f := list(graph[k]))
            yield find_grid(graph, k, f[::-1])


def part1(graph):
    grid, _ = next(find_grids(graph))
    side = len(grid)
    return grid[side // 2][side // 2]


def part2(graph):
    targets = {1: (30, 47), 2: (59, 29), 3: (35, 56)}
    ky, kx = targets[k := 1]

    def delta(d, a, b):
        return [i - j for i, j in zip(d[a], d[b])]

    def samedeltas(c1, c2, a, b):
        return delta(c1, a, b) == delta(c2, a, b)

    for _, v2pos in find_grids(graph):
        if not samedeltas(targets, v2pos, 1, 2):
            continue

        y1, x1 = v2pos[k]
        dy, dx = ky - y1, kx - x1
        ty, tx = v2pos[2026]

        return f'{tx + dx},{ty + dy}'


inputs = open(sys.argv[-1]).read().strip()

lines = parse(inputs)
print(p1 := part1(lines))
print(p2 := part2(lines))

# assert (p1, p2) == (551, '41,53')
