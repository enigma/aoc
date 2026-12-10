import sys
from functools import reduce
from heapq import heappop, heappush
from collections import deque
from itertools import count


DIR = (-1, 1, -1j, 1j)  # UP, DOWN, LEFT, RIGHT


def all_distances(tiles, shelter):
    fringe, dists = deque([shelter]), {shelter: 0}

    while fringe:
        cur = fringe.popleft()
        for d in DIR:
            if (nxt := cur + d) in tiles and nxt not in dists:
                dists[nxt] = dists[cur] + 1
                fringe.append(nxt)

    return dists


def parse_region(region):
    tiles = {y + x * 1j: tile
             for y, row in enumerate(region.strip().splitlines())
             for x, tile in enumerate(row) if tile != '#'}
    robots = {pos for pos, tile in tiles.items() if tile == '@'}
    d2shelter = {pos: dist
                 for shelter, tile in tiles.items() if tile == 'S'
                 for pos, dist in all_distances(tiles, shelter).items()}
    return tiles.keys(), robots, d2shelter


def parse(text):
    return [parse_region(region) for region in text.split('\n\n')]


def shortest_path(tiles, robots, d2shelter):
    fringe, seen, tiebreaker = [(0, 0, 0, tuple(robots))], set(), count()
    while fringe:
        _heu, size, _tiebreaker, pos = heappop(fringe)
        if pos in seen:
            continue
        seen.add(pos)
        if all(d2shelter[robot] == 0 for robot in pos):
            return size
        for d in DIR:
            npos = tuple(r + d if r + d in tiles else r for r in pos)
            if npos not in seen:
                heu = max(d2shelter[p] for p in npos)
                heappush(fringe,
                         (size + 1 + heu, size + 1, next(tiebreaker), npos))
    raise ValueError('Path not found')


def part1(regions):
    return reduce(int.__mul__, [sum(d2shelter[robot] for robot in robots)
                                for _, robots, d2shelter in regions])


def part2(regions):
    return reduce(int.__mul__, [shortest_path(*r) for r in regions])


inputs = open(sys.argv[-1]).read()

regions = parse(inputs)
print(p1 := part1(regions))
print(p2 := part2(regions))

#  assert (p1, p2) == (40609382400, 705219840)
