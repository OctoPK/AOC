import re

operations = dict()

acc = 2026

with open("input") as f:
    for line in f:
        m = re.search(r"(-?\d+) - acc", line)
        m2 = re.search(r"acc \+ (-?\d+)", line)
        condition = re.search(r"if acc [<>] (-?\d+)", line)
        if condition is not None:
            number_condition = int(condition.groups()[0])
            cond = re.search(r"[<>]", line)
            if cond.group(0) == '<' and acc < number_condition:
                if m is not None:
                    acc = int(m.groups()[0]) - acc
                if m2 is not None:
                    acc += int(m2.groups()[0])
            if cond.group(0) == '>' and acc > number_condition:
                if m is not None:
                    acc = int(m.groups()[0]) - acc
                if m2 is not None:
                    acc += int(m2.groups()[0])
        else:
            if m is not None:
                acc = int(m.groups()[0]) - acc
            if m2 is not None:
                acc += int(m2.groups()[0])
    print(f"L'id de la localisation du jour 1 est : {acc}") # 12252155