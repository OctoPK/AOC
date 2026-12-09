from collections import defaultdict

# part one

infos_password = defaultdict()

with open("exemple") as f:
    for line in f:
        line = line.strip().rstrip("\n")
        if ": " in line:
            cle, valeur = line.split(": ", 1)
            infos_password[cle] = valeur

liste_block = list()

def get_password_part_one(password):
    step_N = 1

    string = password["Seed"]
    password_start = int(password["Password start"])
    password_length = int(password["Password length"])

    while len(string) < password_start + password_length:
        substr = string[step_N-1:step_N*2-1]
        reversed_substr = substr[::-1]
        string += reversed_substr
        step_N += 1
        liste_block.append(reversed_substr)
    return string[password_start-1:password_start+password_length-1]

print(f"Mot de passe de la partie 1 : {get_password_part_one(infos_password)}") # pqrpnrkjpnhgkjpq

# part two

STATIC_ADD_PASSWORD_START = 100000000000000

def caractere_en(p):
    return None
print(liste_block)
# print(f"Mot de passe de la partie 2 : {get_password_part_two(infos_password)}")