
nums = []
counts = {}
with open("input1.txt", "r", encoding="utf-8") as f:
    for x in f:
        nums.append(x.strip())


for x in nums:
    stringed = str(x)
    if stringed in counts:
        counts[stringed] += 1
    else:
        counts[stringed] = 1

sortedcounts = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))

counts = list(sortedcounts)
print(counts[0])
print(counts[1])
print(counts[2])

ans = int(counts[0]) * int(counts[1]) * int(counts[2])

print(ans)
