from collections import defaultdict

with open("2026/_inputs/day1.txt", "r") as f:
    data = [int(n) for n in f.read().splitlines()]

m = defaultdict(int)
for d in data:
    m[d] += 1

def part1():
    q = list(dict(sorted(m.items(), key=lambda item: item[1])).keys())
    a, b, c = q[-1], q[-2], q[-3]
    return a*b*c

def part2():
    q = list(dict(sorted(m.items(), key=lambda item: item[1])).keys())
    return q[0]*q[1]*q[2]

print(part1())
print(part2())
