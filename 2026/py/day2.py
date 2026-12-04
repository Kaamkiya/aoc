with open("2026/_inputs/day2.txt", "r") as f:
    data = list(f.read().strip())

next_color = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

def helper(instructions):
    pos = 0
    cur_idx = 0
    for q in instructions:
        increase = (next_color[q] - cur_idx - 1)%6 + 1
        pos += increase
        cur_idx = next_color[q]
    return pos

def part1(data):
    return helper(data)

def part2(data):
    colors = {}
    for c in "roygbv":
        colors[c] = data.count(c)

    data = []
    for c in "rvbgyo":
        data.extend(list(c * colors[c]))
    
    return helper(data)

print(part1(data))
print(part2(data))
