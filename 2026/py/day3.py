with open("2026/_inputs/day3.txt", "r") as f:
    data = [list(r) for r in f.read().splitlines()]

def part1():
    count = 0
    for i, _ in enumerate(data):
        for j, _ in enumerate(data[i]):
            topleft = data[i][j]
            if topleft != "#":
                continue

            n = 1
            while (i+n) < len(data) and (j+n) < len(data[0]):
                topright = data[i][j+n]
                bottomleft = data[i+n][j]
                bottomright = data[i+n][j+n]

                if topleft == topright == bottomleft == bottomright:
                    count += 1
                n += 1
    return count

def part2():
    pass

print(part1())
print(part2())
