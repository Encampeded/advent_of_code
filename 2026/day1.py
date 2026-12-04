import math

with open("input_day1.txt") as f:
    ids: list[int] = [
        int(l) for l in f
    ]

count: dict[int, int] = {}
for id in ids:
    count[id] = count.get(id, 0) + 1

sorted_ids = sorted(count.keys(), key=lambda id : count[id], reverse=True)

print(math.prod(sorted_ids[:3]))
print(math.prod(sorted_ids[-3:]))
