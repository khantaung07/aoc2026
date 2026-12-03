# for each point, need to find 3 other matching points

with open("day3.in") as f:
    grid = [list(line.strip()) for line in f]


rows = len(grid)
cols = len(grid[0])

res = 0

'''
part 1

for r in range(rows):
    for c in range(cols):
        if grid[r][c] != '#':
            continue

        for s in range(1, min(rows-r, cols-c)):
            if (grid[r+s][c] == '#' and
                grid[r][c+s] == '#' and
                grid[r+s][c+s] == '#'):
                res += 1

print(res)
'''

for r in range(rows):
    for c in range(cols):
        if grid[r][c] != '#':
            continue

        for dr in range(rows - r):
            for dc in range(1, cols - c):

                # Check boundaries
                if r + dr + dc >= rows or c - dr < 0:
                    continue

                # Check the remaining three corners
                if (grid[r + dr][c + dc] == '#' and
                    grid[r + dc][c - dr] == '#' and
                    grid[r + dr + dc][c + dc - dr] == '#'):
                    res += 1

print(res)