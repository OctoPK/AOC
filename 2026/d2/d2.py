# part one

waypoint_patter = ['r', 'o', 'y', 'g', 'b', 'v']
index = 0
total_distance = 0
distance_unitaire = 0

with open("input") as f:
    for waypoint in f.readline():
        distance_unitaire = 1
        index += 1
        if index >= len(waypoint_patter):
            index = 0
        while index != waypoint_patter.index(waypoint):
            index += 1
            if index >= len(waypoint_patter):
                index = 0
            distance_unitaire += 1
        total_distance += distance_unitaire
    print(f"Distance part one : {total_distance}")

# part two

def getDistance()