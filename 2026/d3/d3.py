# part one
import time

input = []

with open("input") as f:
    for line in f:
        input.append(list(line.strip()))

# print(f"input : {input} size : {len(input)}")

number_input = 0
size_input = len(input)

for size_square in range(2, size_input+1):
    for i, row in enumerate(input):
        for j, char in enumerate(row):
            if not (i + size_square - 1 > size_input-1 or j + size_square - 1 > size_input-1):
                # print(f"i : {i}, j : {j}, char : {char}, size : {size_square - 1}, size input : {size_input}")
                # print(f"caractère carré size : {size_square - 1} "
                #       f"haut gauche {input[i][j]} ({i}, {j})"
                #       f"haut droite {input[i + size_square - 1][j]} ({i + size_square - 1}, {j})"
                #       f"bas gauche {input[i][j + size_square - 1]} ({i}, {j + size_square - 1})"
                #       f"bas droite {input[i + size_square - 1][j + size_square - 1] } ({i + size_square - 1}, {j + size_square - 1})")
                if (input[i][j] == '#'
                        and input[i + size_square - 1][j] == '#'
                        and input[i][j + size_square - 1] == '#'
                        and input[i + size_square - 1][j + size_square - 1] == '#'
                ):
                    number_input += 1

print(f"Nombre de carré partie 1 : {number_input}") # 292


# part two

input = []

with open("input") as f:
    for line in f:
        input.append(list(line.strip()))

liste = set()

for i, row in enumerate(input):
    for j, char in enumerate(row):
        if char == '#':
            liste.add((i, j))

square_find = set()

for i, A in enumerate(liste):
    for j, B in enumerate(liste):
        if A != B:
            vec_AB = (B[0] - A[0], B[1] - A[1])
            # rotation du vecteur de 90° (-dy, dx)
            vec_rotate = (-vec_AB[1], vec_AB[0])

            # on ajoute ce vecteur perpendiculaire au points A et B pour avoir C et D
            C = (A[0] + vec_rotate[0], A[1] + vec_rotate[1])
            D = (B[0] + vec_rotate[0], B[1] + vec_rotate[1])
            if C in liste and D in liste:
                l = [A, B, C, D]
                l.sort( key=lambda point: (point[0], point[1]))
                square_sort = tuple(l)
                square_find.add(square_sort)

print(f"Nombre de carré partie 2 : {len(square_find)}") # 1021