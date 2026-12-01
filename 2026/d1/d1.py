# part one
import math

dico = dict()

with open("input") as f:
    for line in f:
        number = int(line)
        if number not in dico.keys():
            dico[number] = 1
        else:
            dico[number] += 1
    dico_trier = sorted(dico.items(), key=lambda x: x[1], reverse=True)
    top_3 = dico_trier[:3]
    result = math.prod((el[0] for el in top_3))

    print(f"Résultat du premier jour partie 1 : {result}") # 33712536

# part two

dico_trier = sorted(dico.items(), key=lambda x: x[1], reverse=False)
top_3 = dico_trier[:3]
result = math.prod((el[0] for el in top_3))
print(f"Résultat du premier jour partie 2 : {result}") # 39373224
