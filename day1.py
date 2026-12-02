from collections import Counter

with open("day1.in") as f:
    freq = Counter(map(int, f.read().split()))

most_common = freq.most_common()

print(most_common[-1][0] * most_common[-2][0] * most_common[-3][0])