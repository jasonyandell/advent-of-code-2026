import math
from collections import Counter

from helpers import read_lines

DAY = "01"


def parse(lines: list[str]) -> list[int]:
    return [int(line) for line in lines]


def frequency_product(data: list[int], section: slice) -> int:
    counts = Counter(data)
    frequency = counts.most_common()[section]
    return math.prod(x for x, _ in frequency)


def part1(data: list[int]) -> int:
    return frequency_product(data, slice(0, 3))


def part2(data: list[int]) -> int:
    return frequency_product(data, slice(-3, None))


if __name__ == "__main__":
    sample = parse(read_lines(f"{DAY}-sample"))
    print("p1 sample:", part1(sample))
    real = parse(read_lines(DAY))
    print("p1:", part1(real))
    print("p2 sample:", part2(sample))
    print("p2:", part2(real))
