
nums = []
counts = {}
with open("input.txt", "r", encoding="utf-8") as f:
    for x in f:
        nums.append(x.strip())


for x in nums:
    stringed = str(x)
    if stringed in counts:
        counts[stringed] += 1
    else:
        counts[stringed] = 1

sortedcounts = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))

sorteddowncounts = dict(sorted(counts.items(), key=lambda item: item[1]))

counts = list(sortedcounts)

counts2 = list(sorteddowncounts)
print(counts[0])
print(counts[1])
print(counts[2])

ans = int(counts[0]) * int(counts[1]) * int(counts[2])
ans2 = int(counts2[0]) * int(counts2[1]) * int(counts2[2])

print(ans)
print(ans2)
