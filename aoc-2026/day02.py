givenstr = ""

with open("day02.in", "r", encoding="utf-8") as f:
    for x in f:
        givenstr = x.strip()



# maxdist is 6
# mindist is 1

def looparound(curpos, endpos):
    return (len(colors)-curpos)+endpos

colorcount = {
    "r": 0,
    "o": 0,
    "y": 0,
    "g": 0,
    "b": 0,
    "v": 0
}
colors = ["r", "o", "y", "g", "b", "v"]
dist = 0
currentpos = "r"
print(givenstr)
print(colors.index("o"))

for char in givenstr:
    print(char)
    if colors.index(currentpos) > colors.index(char):
        dist += looparound(colors.index(currentpos), colors.index(char))
    elif colors.index(currentpos) == colors.index(char):
        dist += 6
    else:
        dist += colors.index(char) - colors.index(currentpos)
    currentpos = char
    print("next position: " + currentpos)
    print("Dist: " + str(dist))


    colorcount[char] += 1

print(dist)

# question 2:
# for char in givenstr:
#


print(colorcount["r"] * 6 + (colorcount["o"] * 6 - 1) + (colorcount["y"] * 6 - 1) + (colorcount["g"] * 6 - 1) + (colorcount["b"] * 6 - 1) + (colorcount["v"] * 6 - 1))





