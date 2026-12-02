with open("day2.in") as f:
    instructions = f.read().strip()

mapping = {c: i for i, c in enumerate("roygbv")}

distance = 0
cur = 0

for instruction in instructions:
    nxt = mapping[instruction]
    distance += (nxt - cur) % 6 or 6
    cur = nxt

# print(distance)


# part 2

from collections import Counter

freq = Counter(instructions.strip())

res = 6 * freq['r']
cur = 0

for c in "vbgyo":
    if freq[c] > 0:
        nxt = mapping[c]
        res += (nxt - cur) % 6
        res += 6 * (freq[c] - 1)
        cur = nxt

print(res)