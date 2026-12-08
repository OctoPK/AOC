from collections import defaultdict

infos_password = defaultdict()

with open("input") as f:
    for line in f:
        line = line.strip().rstrip("\n")
        if ": " in line:
            cle, valeur = line.split(": ", 1)
            infos_password[cle] = valeur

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
    return string[password_start-1:password_start+password_length-1]

# print(string[password_start-1:password_start+password_length-1])
print(f"Mot de passe de la partie 1 : {get_password_part_one(infos_password)}") # pqrpnrkjpnhgkjpq