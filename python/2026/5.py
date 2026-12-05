import sys


def parse(inputs):
    fns = []
    for part in inputs.strip().split():
        if 'bksp' in part:
            f = lambda n: n // 10
        elif 'oct' in part:
            f = lambda n: int(oct(n)[2:])
        elif '->' in part:
            pp = part[1:-1].split('->')
            f = lambda n, pp=pp: int(str(n).replace(*pp))
        elif part.startswith('[/'):
            d = int(part[2:-1])
            f = lambda n, d=d: n // d
        elif part.startswith('[*'):
            d = int(part[2:-1])
            f = lambda n, d=d: n * d
        else:
            d = int(part[1:-1])
            f = lambda n, d=d: n * 10 + d
        fns.append(f)
    return fns


def part1(buttons):
    seen = last = {0}
    for _ in range(3):
        fringe = {f(val) for val in last for f in buttons}
        seen |= (last := fringe)
    return sum(seen)


def part2(buttons):
    seen = last = {0}
    while True:
        fringe = {v for v in {f(val) for val in last for f in buttons}
                  if v not in seen and v < 10_000}
        if not fringe:
            break
        seen |= (last := fringe)
    return sum(seen)


inputs = open(sys.argv[-1]).read().strip()

lines = list(parse(inputs))
print(part1(lines))
print(part2(lines))
