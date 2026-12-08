import sys


def parse(inputs):
    s, start, size = [i.split()[-1] for i in inputs.splitlines()]
    return s, int(start), int(size)


def find_index(size, i):
    while (offset := i - size) >= 0:
        step = int(1 + (1 + 8 * offset)**.5) // 2
        i = (step * (step + 3)) // 2 - offset - 2
    return i


def part1(pp):
    s, start, size = pp
    return ''.join(s[find_index(len(s), start + i - 1)] for i in range(size))


def part2(pp):
    s, start, size = pp
    return part1((s, start + 100000000000000, size))


inputs = open(sys.argv[-1]).read().strip()

lines = parse(inputs)
print(p1 := part1(lines))
print(p2 := part2(lines))

# assert (p1, p2) == ('krbknbpwkngqpwkr', 'bgqkwkrbgqpwnkrb')
