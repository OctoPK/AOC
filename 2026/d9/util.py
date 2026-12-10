time_to_print_trace = {
    '.': 0,
    '#': 0,
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

DIRECTIONS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

dict_trace_with_combinaison_directions = {
    '|': ((-1, 0), (1, 0)),
    '-': ((0, -1), (0, 1)),
    'F': ((0, 1), (1, 0)),
    '7': ((0, -1), (1, 0)),
    'L': ((-1, 0), (0, 1)),
    'J': ((-1, 0), (0, -1))
}

dict_directions_possible_trace_for_join = {
    (1, 0): ['|', 'J', 'L'],
    (-1, 0): ['|', 'F', '7'],
    (0, 1): ['-', 'J', '7'],
    (0, -1): ['-', 'F', 'L'],
}

def print_mainboard(mb):
    for l in mb:
        for c in l:
            print(c, end='')
        print(end='\n')

def dans_grille(x, y, mainboard):
    return 0 <= x < len(mainboard) and 0 <= y < len(mainboard[0])

def get_possible_direction(x, y, mainboard):
    if mainboard[x][y] != '.':
        return list()

    joinable = is_joinable(x, y, mainboard)
    if joinable[0]:
        return joinable[1]

    possible_direction = list(tuple())
    for dx, dy in DIRECTIONS:
        nx, ny = x + dx, y + dy
        if dans_grille(nx, ny, mainboard) and mainboard[nx][ny] != '#':
            if (
                    dx == 1 and mainboard[nx][ny] not in ['-', 'F', '7']
                    or dx == -1 and mainboard[nx][ny] not in ['-', 'L', 'J']
                    or dy == 1 and mainboard[nx][ny] not in ['|', 'F', 'L']
                    or dy == -1 and mainboard[nx][ny] not in ['|', '7', 'J']
            ):
                possible_direction.append((dx, dy))


    return possible_direction

def is_joinable(x, y, mainboard):
    for trace, directions in dict_trace_with_combinaison_directions.items():
        dx1, dy1 = directions[0][0], directions[0][1]
        dx2, dy2 = directions[1][0], directions[1][1]
        nx1, ny1 = x + dx1, y + dy1
        nx2, ny2 = x + dx2, y + dy2
        if dans_grille(nx1, ny1, mainboard) and dans_grille(nx2, ny2, mainboard):
            if (mainboard[nx1][ny1] in dict_directions_possible_trace_for_join[(dx1, dy1)]
            and mainboard[nx2][ny2] in dict_directions_possible_trace_for_join[(dx2, dy2)]):
                return True, [(dx1, dy1), (dx2, dy2)]
    return False, None

# 1 c'est pour droite ou bas
# et -1 c'est pour gauche ou haut
def get_trace (liste_coordonnée: list[tuple[int, int]], mainboard):
    A = liste_coordonnée[0]
    B = liste_coordonnée[1]

    if (A[0] == -1 and B[0] == 1
        or A[0] == 1 and B[0] == -1):
        return '|'
    if (A[0] == -1 and B[1] == -1
        or A[1] == -1 and B[0] == -1):
        return 'J'
    if (A[0] == -1 and B[1] == 1
        or A[1] == 1 and B[0] == -1):
        return 'L'
    if (A[0] == 1 and B[1] == -1
        or A[1] == -1 and B[0] == 1):
        return '7'
    if (A[0] == 1 and B[1] == 1
        or A[1] == 1 and B[0] == 1):
        return 'F'
    if (A[1] == -1 and B[1] == 1
        or A[1] == 1 and B[1] == -1):
        return '-'
    return None