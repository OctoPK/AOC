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

print(f"Nombre de carré : {number_input}") # 292
