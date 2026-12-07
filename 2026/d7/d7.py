# part one
from functools import cache

dico_coordinate = dict()

with open("input") as f:
    for line in f:
        s = line.rstrip("\n").split(" ")
        if s[2] == "at":
            coordinate = s[3].split(",")
            dico_coordinate[s[0]] = ("at", (int(coordinate[0]), int(coordinate[1])))
        elif s[3] == "from":
            coordinate = s[2].split(",")
            dico_coordinate[s[0]] = ("from", s[4], (int(coordinate[0]), int(coordinate[1])))
        elif s[2] == "between":
            dico_coordinate[s[0]] = ("between", s[3], s[5])

@cache
def position(nom):
    tmp = dico_coordinate[nom]
    if tmp[0] == "at":
        return dico_coordinate.get(nom)[1]
    if tmp[0] == "from":
        point = position(tmp[1])
        return tmp[2][0] + point[0], tmp[2][1] + point[1]
    if tmp[0] == "between":
        point1 = position(tmp[1])
        point2 = position(tmp[2])
        return (point1[0] + point2[0])//2, (point1[1] + point2[1])//2
    assert False, "Il y a une erreur quelque part"


print(position("SHOVEL")) # 19379,10762