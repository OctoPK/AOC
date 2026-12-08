# part one
from functools import cache
from collections import deque, defaultdict
import z3

dico_coordinate = dict()

known_coordinate = dict()
dico_coordinate_equation_mention = defaultdict(list)
point_known = deque()


with open("input") as f:
    for line in f:
        s = line.rstrip("\n").split(" ")
        if s[2] == "at":
            coordinate = s[3].split(",")
            dico_coordinate[s[0]] = ("at", (int(coordinate[0]), int(coordinate[1])))
            point_known.append(s[0])
            known_coordinate[s[0]] = (int(coordinate[0]), int(coordinate[1]))
        elif s[3] == "from":
            coordinate = s[2].split(",")
            dico_coordinate[s[0]] = ("from", s[4], (int(coordinate[0]), int(coordinate[1])))
            equations = ("from", s[0], s[4], (int(coordinate[0]), int(coordinate[1])))
            dico_coordinate_equation_mention[s[4]].append(equations)
            dico_coordinate_equation_mention[s[0]].append(equations)
        elif s[2] == "between":
            dico_coordinate[s[0]] = ("between", s[3], s[5])
            equations = ("between", s[0], s[3], s[5])
            dico_coordinate_equation_mention[s[3]].append(equations)
            dico_coordinate_equation_mention[s[5]].append(equations)
            dico_coordinate_equation_mention[s[0]].append(equations)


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


print(f"Position de SHOVEL : {position("SHOVEL")}") # 19379,10762

# part two

def resoudre(equation, connu):
    # equation : from, Y, X, coor
    # Y = X + coor
    if equation[0] == "from":
        if equation[1] in connu and equation[2] not in connu:
            coord_Y = connu[equation[1]]
            coord = equation[3]
            coord_X = (coord_Y[0] - coord[0], coord_Y[1] - coord[1])
            return equation[2], coord_X
        if equation[2] in connu and equation[1] not in connu:
            coord_X = connu[equation[2]]
            coord = equation[3]
            coord_Y = (coord_X[0] + coord[0], coord_X[1] + coord[1])
            return equation[1], coord_Y

    # equation : between, Z, X, Y
    # Z = (X + Y) // 2
    if equation[0] == "between":
        inconnus = [nom for nom in equation[1:] if nom not in connu]
        if len(inconnus) != 1:
            return None
        if inconnus[0] == equation[1]:
            coord_X = connu[equation[2]]
            coord_Y = connu[equation[3]]
            assert (coord_X[0] + coord_Y[0]) % 2 == 0 and (coord_Y[1] + coord_X[1]) % 2 == 0, f"Vérification parité non impaire (Z: {equation[1]} X : {coord_X} Y : {coord_Y})"
            return equation[1], ((coord_X[0] + coord_Y[0]) // 2, (coord_X[1] + coord_Y[1]) // 2)
        if inconnus[0] == equation[2]:
            coord_Z = connu[equation[1]]
            coord_Y = connu[equation[3]]
            # car Y = 2Z - X
            return equation[2], (coord_Z[0]*2 - coord_Y[0], coord_Z[1]*2 - coord_Y[1])
        if inconnus[0] == equation[3]:
            coord_Z = connu[equation[1]]
            coord_X = connu[equation[2]]
            return equation[3], (coord_Z[0]*2 - coord_X[0], coord_Z[1]*2 - coord_X[1])
    return None

def position_part_two(nom_to_find):
    while point_known and nom_to_find not in known_coordinate.keys():
        nom = point_known.popleft()
        for equation in dico_coordinate_equation_mention[nom]:
            resultat = resoudre(equation, known_coordinate)
            if resultat is not None:
                point_known.append(resultat[0])
                known_coordinate[resultat[0]] = resultat[1]
    print(len(known_coordinate), len(dico_coordinate_equation_mention))
    return known_coordinate[nom_to_find]

# try:
#     print(position_part_two("X"))
# finally:
#     print(dico_coordinate_equation_mention.get("X"))
#     print(dico_coordinate_equation_mention.get("GWSP"))
#     print(dico_coordinate_equation_mention.get("NGNWH"))
#     print(dico_coordinate_equation_mention.get("NBG"))
#     print(dico_coordinate_equation_mention.get("RTDM"))
#     print(dico_coordinate_equation_mention.get("FDSR"))
#     print(dico_coordinate_equation_mention.get("SHNCNW"))
#     print(dico_coordinate_equation_mention.get("PCSH"))

variables = {}

def point(nom):
    if nom not in variables:
        variables[nom] = (z3.Int(nom + "_x"), z3.Int(nom + "_y"))
    return variables[nom]

solver = z3.Solver()

with open("input") as f:
    for line in f:
        s = line.rstrip("\n").split(" ")
        if s[2] == "at":
            x, y = map(int, s[3].split(","))
            zx, zy = point(s[0])
            solver.add(zx == x, zy == y)
        elif s[3] == "from":
            dx, dy = map(int, s[2].split(","))
            zx, zy = point(s[0])
            ax, ay = point(s[4])
            solver.add(zx == ax + dx, zy == ay + dy)
        elif s[2] == "between":
            zx, zy = point(s[0])
            ax, ay = point(s[3])
            bx, by = point(s[5])
            solver.add(zx == (ax + bx) / 2, zy == (ay + by) / 2)

assert solver.check() == z3.sat
model = solver.model()
x, y = point("X")
print(f"Position de X : {model[x]}, {model[y]}")