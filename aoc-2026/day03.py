forest = []
count=0

with open("day03.in", "r", encoding="utf-8") as f:
    for x in f:
        forest.append([])
        newstr = x.strip()
        for y in newstr:
            forest[count].append(y)
        count += 1

# this function finds how many squares can be made at a position, looking at a specific distance
# find x and y, then integrate on each dist (like radius) to find.
def findsquare(dist, x, y):
    if (x >= 0 and x < len(forest[0]) and y >= 0 and y < len(forest)):
        return (forest[y][x] == forest[y-dist][x+dist] == forest[y+dist][x+dist] == forest[y+dist][x+dist])




print(forest)




