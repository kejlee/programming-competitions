givenstr = ""

with open("day02.in", "r", encoding="utf-8") as f:
    for x in f:
        givenstr = x.strip()



# maxdist is 6
# mindist is 1

def looparound(curpos, endpos):
    return (len(colors)-curpos)+endpos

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

print(dist)

# question 2:
# for char in givenstr:
#





