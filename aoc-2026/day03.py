import math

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

def findsquares(y, x):
    numsquares = 0
    for dist in range(1, len(forest)):
        if y + dist < len(forest) and x + dist < len(forest[0]):
            if forest[y][x] == forest[y+dist][x] == forest[y][x+dist] == forest[y+dist][x+dist] == "#":
                numsquares += 1
                # print(str(y) + ", " + str(x))
    return numsquares

total = 0

for y in range(len(forest)):
    for x in range(len(forest[0])):
        total += findsquares(y, x)


#part two:


def findsquares2(y, x):
    numsquares = 0
    for dist in range(1, len(forest)):
        if y + dist < len(forest) and x + dist < len(forest[0]):
            if forest[y][x] == forest[y+dist][x] == forest[y][x+dist] == forest[y+dist][x+dist] == "#":
                numsquares += 1
                # print(str(y) + ", " + str(x))
    return numsquares
#we have our distance here
#uhhh maybe compare distances??? not really tho, this doesnt make sense
def find_distance(y1, x1, y2, x2):
    return math.sqrt(((y2-y1) ** 2) + ((x2-x1) ** 2))



print(total)




