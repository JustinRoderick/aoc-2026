from collections import Counter

def part1(data: str) -> int:
    lines = data.splitlines()
    counter = Counter(lines)
    most_common = counter.most_common(3)
    return int(most_common[0][0]) * int(most_common[1][0]) * int(most_common[2][0])


def part2(data: str) -> int:
    lines = data.splitlines()
    lines = data.splitlines()
    counter = Counter(lines)
    most_common = counter.most_common()
    return int(most_common[-1][0]) * int(most_common[-2][0]) * int(most_common[-3][0])
