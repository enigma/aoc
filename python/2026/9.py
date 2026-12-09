import sys


DIR = (-1, 1, -1j, 1j)  # UP, DOWN, LEFT, RIGHT
TILE2DIR = {
    '|': {-1, 1}, '-': {-1j, 1j},
    'F': {1, 1j}, '7': {1, -1j},
    'L': {-1, 1j}, 'J': {-1, -1j},
}
COST = dict(zip('|-F7LJ', [2, 3, 5, 7, 11, 13]))


def parse(text):
    return {
        y + x * 1j: {y + x * 1j + d
                     for d in (DIR if tile == '.' else TILE2DIR[tile])}
        for y, row in enumerate(text.strip().splitlines())
        for x, tile in enumerate(row)
        if tile != '#'
    }


def propagate(graph, single_loop=False):
    while True:
        changed = False
        for p, v in graph.items():
            # A connection must be possible in both directions
            possible = {q for q in v if p in graph.get(q, ())}
            # A neighbor with only two exits must use both of them
            required = {q for q in possible if len(graph[q]) == 2}
            if len(required) == 2:
                possible = required

            if single_loop and len(required) == 1 and len(possible) > 2:
                # Follow the forced chain to its other unresolved endpoint
                previous, end = p, next(iter(required))
                count = 2
                while len(graph[end]) == 2:
                    exits = graph[end] - {previous}
                    previous, end = end, next(iter(exits))
                    count += 1
                if count < len(graph):
                    possible.discard(end)

            if possible != v:
                graph[p] = possible
                changed = True
        if not changed:
            return


def score(graph):
    return sum(
        COST[shape] * (1 + int(p.real) + 1000 * int(p.imag))
        for p, neighbors in graph.items()
        for shape, directions in TILE2DIR.items()
        if {q - p for q in neighbors} == directions
    )


def part1(graph):
    propagate(graph)
    return score(graph)


def part2(graph):
    propagate(graph, single_loop=True)
    return score(graph)


inputs = open(sys.argv[-1]).read()

graph = parse(inputs)
print(p1 := part1(graph))
print(p2 := part2(graph))

#  assert (p1, p2) == (8072985006, 8701547557)
