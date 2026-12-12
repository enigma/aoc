import sys
from collections import defaultdict
from math import inf
from heapq import heappush, heappop


DY = [0, -1,  0, 1]
DX = [1,  0, -1, 0]
DD = tuple(zip(DY, DX))


def parse_room(room: str):
    return {(y, x): tile
            for y, row in enumerate(room.splitlines())
            for x, tile in enumerate(row)
            if tile != '#'}


def parse(text):
    rooms = {}
    for room in text.split('\n\n\n'):
        header, recursive, mundane = room.split('\n\n')
        rooms[header[-3]] = (mundane.index('\n'), *map(parse_room, [recursive, mundane]))
    return rooms


def all_distances(graph, u):
    dists = {u: 0}
    fringe = [(0, u)]
    while fringe:
        steps, p = heappop(fringe)
        if steps != dists[p]:
            continue
        for n, d in graph[p].items():
            dsteps = d + steps
            if dsteps < dists.get(n, inf):
                dists[n] = dsteps
                heappush(fringe, (dsteps, n))
    return dists


def neigh(y, x):
    return ((y + dy, x + dx) for dy, dx in DD)


def perimeter_distances(cache, rooms, room, depth):
    if (m := cache.get(cache_key := (room, depth))) is not None:
        return m
    res, graph = {}, defaultdict(dict)

    if depth == 0:
        whole_side, _, tiles = rooms[room]
    else:
        side, recursive, _ = rooms[room]
        child_side = side ** depth
        whole_side = child_side * side
        for (cy, cx), child in recursive.items():
            for cp, dist in perimeter_distances(cache, rooms, child, depth - 1).items():
                u, v = [(child_side * cy + y, child_side * cx + x) for y, x in cp]
                graph[u][v] = graph[v][u] = dist
        tiles = graph.keys()

    for u in tiles:
        for v in neigh(*u):
            if v in tiles:
                graph[u][v] = graph[v][u] = 1
    perimeter = sorted((y, x) for y, x in graph if x == 0 or y == 0 or whole_side - 1 in (y, x))

    for i, u in enumerate(perimeter[:-1]):
        dists = all_distances(graph, u)
        for v in perimeter[i + 1:]:
            if (d := dists.get(v)) is not None:
                res[u, v] = d

    cache[cache_key] = res
    return res



def part1(rooms):
    depth, side = 9, rooms['T'][0]
    return min(dist
               for ((_, ux), (_, vx)), dist in perimeter_distances({}, rooms, 'T', depth).items()
               if {ux, vx} == {0, side**(depth + 1) - 1}) 
        

lines = open(sys.argv[-1]).read().strip()

rooms = parse(lines)
print(p1 := part1(rooms))

# assert p1 == 924438877889258
