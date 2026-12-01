import fileinput

from collections import defaultdict

ids = [int(x) for x in fileinput.input()]

counts: defaultdict[int, int] = defaultdict(int)

for one_id in ids:
    counts[one_id] += 1

sorted_dict = list(sorted(counts.items(), key=lambda item: item[1]))

print(f"Part 1: {sorted_dict[-1][0] * sorted_dict[-2][0] * sorted_dict[-3][0]}")
print(f"Part 2: {sorted_dict[0][0] * sorted_dict[1][0] * sorted_dict[2][0]}")
