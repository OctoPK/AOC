# part one

# Je ne prend pas des blocs de taille p, mais je prend chaque début d'un bloc p donc je prend chaque colonne
# et je regarde si, il y a le même character (avec le set, les mêmes characters sont regroupé au même endroit donc, il me reste juste
# à regarder si elle est de taille <= 1 car les ? sont retiré de l'équation, donc si la ligne est rempli de ?, alors le set serais vide
def get_nb_instruction(line):
    for p in range(1, len(line)+1, 1):
        i = 0
        list_string = list()
        while i < p:
            list_string.append(set(line[i::p]) - {"?"})
            i += 1
        if all(len(el) <= 1 for el in list_string):
            return p
    return None


total_instruction = 0

with open("input") as f:
    for line in f:
        line = line.strip().rstrip("\n")
        p = get_nb_instruction(line)
        total_instruction += p


print(f"Nombre d'instruction part one : {total_instruction}") # 8126

# part two

total_instruction = 0

with open("input") as f:
    string = ""
    for line in f:
        string += line.strip().rstrip("\n")
    total_instruction = get_nb_instruction(string)

print(f"Nombre d'instruction part two : {total_instruction}") # 8126
