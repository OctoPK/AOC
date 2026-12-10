# part one
from collections import deque
import util
mainboard = list(list())

with open("input") as f:
    mainboard = [list(line.rstrip("\n")) for line in f]

mainboard_possible_direction = dict(list(tuple()))
trace_deque_with_2_possible_direction = deque()

def initialisation():
    for i, line in enumerate(mainboard):
        for j, char in enumerate(mainboard):
            liste_possible_direction = util.get_possible_direction(i, j, mainboard)
            mainboard_possible_direction[(i, j)] = liste_possible_direction
            if len(liste_possible_direction) == 2:
                trace_deque_with_2_possible_direction.append((i, j))

initialisation()

# util.print_mainboard(mainboard)

while len(trace_deque_with_2_possible_direction) > 0:
    (x, y) = trace_deque_with_2_possible_direction.popleft()
    mainboard[x][y] = util.get_trace(mainboard_possible_direction[(x, y)], mainboard)
    for direction in mainboard_possible_direction[(x, y)]:
        nx, ny = x + direction[0], y + direction[1]
        if (nx, ny) in trace_deque_with_2_possible_direction:
            trace_deque_with_2_possible_direction.remove((nx, ny))
        if util.dans_grille(nx, ny, mainboard):
            liste_possible_direction = util.get_possible_direction(nx, ny, mainboard)
            mainboard_possible_direction[(nx, ny)] = liste_possible_direction
            if len(liste_possible_direction) == 2:
                trace_deque_with_2_possible_direction.append((nx, ny))

    # trouvé un moyen pour ne pas avoir besoin de faire ça
    if len(trace_deque_with_2_possible_direction) == 0:
        initialisation()

# print()
# util.print_mainboard(mainboard)

total_print_time = 0

for x, line in enumerate(mainboard):
    for y, char in enumerate(mainboard[x]):
        total_print_time += util.time_to_print_trace[char] * (1 + x + y * 1000)

print(f"Temps total d'impression pour la partie 1 : {total_print_time}")