import sys


def parse(inputs):
    return list(i.strip() for i in inputs.splitlines())


def pattern_for_size(barcode, size):
    res = ['?'] * size
    for i in range(size):
        for c in barcode[i::size]:
            if res[i] == '?':
                res[i] = c
            if c == '?' or c == res[i]:
                continue
            return None
    return res


def find_pattern(barcode):
    for size in range(1, len(barcode)):
        if p := pattern_for_size(barcode, size):
            return p
    return barcode


def part1(codes):
    return sum(len(find_pattern(c)) for c in codes)


def part2(codes):
    return len(find_pattern(''.join(codes)))


inputs = open(sys.argv[-1]).read().strip()

lines = list(parse(inputs))
print(part1(lines))
print(part2(lines))
