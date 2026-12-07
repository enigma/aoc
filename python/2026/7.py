# /// script
# requires-python = ">=3.14"
# dependencies = [
#  "z3-solver"
# ]
# ///

import sys
from collections import defaultdict
from z3 import Solver, FreshReal, sat


def solve(lines):
    solver = Solver()
    v2pos = defaultdict(lambda: (FreshReal(), FreshReal()))

    for line in lines:
        t, *parts = line.split()
        match parts:
            case ['is', 'at', c]:
                x, y = map(int, c.split(','))
            case ['is', c, 'from', anchor]:
                dx, dy = map(int, c.split(','))
                bx, by = v2pos[anchor]
                x, y = bx + dx, by + dy
            case ['is', 'between', a, 'and', b]:
                ax, ay = v2pos[a]
                bx, by = v2pos[b]
                x, y = (ax + bx) / 2, (ay + by) / 2
            case _:
                raise ValueError(f'Impossible {line=}')

        px, py = v2pos[t]
        solver.add(px == x, py == y)

    if (check := solver.check()) != sat:
        raise ValueError(f'Could not SAT {check=}')

    model = solver.model()
    return [f"{x},{y}"
            for k in ['SHOVEL', 'X']
            for x, y in [[model[c] for c in v2pos[k]]]]


inputs = open(sys.argv[-1]).read().strip()
p1, p2 = solve(inputs.splitlines())
print(p1)
print(p2)

# assert p1 == '14500,16325'
# assert p2 == '19344,15159'
