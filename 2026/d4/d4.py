# part one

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
