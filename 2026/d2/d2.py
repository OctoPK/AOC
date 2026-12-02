# part one
import time

waypoint_patter = ['r', 'o', 'y', 'g', 'b', 'v']
index = 0
total_distance = 0

def get_distance(waypoint, i):
    distance_unitaire = 1
    index = i + 1
    if index >= len(waypoint_patter):
        index = 0
    while index != waypoint_patter.index(waypoint):
        index += 1
        if index >= len(waypoint_patter):
            index = 0
        distance_unitaire += 1
    return distance_unitaire, index

with open("input") as f:
    for waypoint in f.readline():
        distance_unitaire, index = get_distance(waypoint, index)
        total_distance += distance_unitaire
    print(f"Distance part one : {total_distance}") # 3840

# part two

dico = {
    'r': 0,
    'o': 0,
    'y': 0,
    'g': 0,
    'b': 0,
    'v': 0
}

index = 0
total_distance = 0

def is_dico_empty():
    return all(v == 0 for v in dico.values())

with open("input") as f:
    for waypoint in f.readline():
        dico[waypoint] += 1
    while not is_dico_empty():
        best_distance = ('', 0)
        for k, v in dico.items():
            if v > 0:
                distance, i = get_distance(k, index)
                if distance > best_distance[1]:
                    best_distance = (k, distance)
        distance, index = get_distance(best_distance[0], index)
        dico[best_distance[0]] -= 1
        total_distance += distance
    print(f"Distance part two : {total_distance}") # 6493