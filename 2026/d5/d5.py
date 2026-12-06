import itertools
from collections import deque

# part one

exemple = "[9] [*9] [/2] [1->9] [oct] [bksp]"

def parse_buttons(s: str):
    list_buttons = s.split(" ")
    dict_buttons = dict()
    for button in list_buttons:
        button = button.strip("[").strip("]")
        if len(button) == 1:
            dict_buttons[button] = (append_number, int(button))
        elif button.startswith("*"):
            dict_buttons[button] = (multiply_number, int(button[1]))
        elif button.startswith("/"):
            dict_buttons[button] = (divide_number, int(button[1]))
        elif "->" in button:
            dict_buttons[button] = (replace_number, (int(button[0]), int(button[-1])))
        elif button == "oct":
            dict_buttons[button] = (to_octal_representation, None)
        elif button == "bksp":
            dict_buttons[button] = (remove_right_digit, None)
    return dict_buttons

def append_number(value: object, button: object):
    str_value = str(value)
    str_buttons = str(button)
    return int(str_value+str_buttons)

def multiply_number(value: object, button: object):
    value = int(value)
    buttons = int(button)
    return  int(value * buttons)

def divide_number(value: object, button: object):
    value = int(value)
    button = int(button)
    return int(value // button)

def replace_number(value: object, button: tuple[object, object]):
    return int(str(value).replace(str(button[0]), str(button[-1])))

def to_octal_representation(value: object, arg=None):
    return int(format(int(value), "o"))

def remove_right_digit(value: object, arg=None):
    if len(str(value)) > 1:
        return int(str(value)[:-1])
    return 0

def get_sum_number_reachable(dict_buttons: dict):
    set_value = set()

    for n in range(0, 4):
        for suite in itertools.product(dict_buttons.keys(), repeat=n):
            value = 0
            for el in suite:
                button_element = dict_buttons[el]
                value = button_element[0](value, button_element[1])
            set_value.add(value)

    return sum(set_value)

print(f"(exemple) Somme de tout les nombres possibles en 3 bouttons maximun : {get_sum_number_reachable(parse_buttons(exemple))}")

with open("input") as f:
    buttons = parse_buttons(f.read().strip().rstrip("\n"))
    sum_reachable_number = get_sum_number_reachable(buttons)

    print(f"(input part one) Somme de tout les nombres possibles en 3 bouttons maximun: {sum_reachable_number}") # 21505

# part two

def get_sum_number_reachable2(dict_buttons: dict):
    set_value = set()
    set_value.add(0)
    bfs_deque = deque()
    bfs_deque.append(0)
    while bfs_deque:
        el = bfs_deque.popleft()
        for buttons in dict_buttons.values():
            tmp = buttons[0](el, buttons[1])
            if tmp <= 9999 and tmp not in set_value:
                bfs_deque.append(tmp)
                set_value.add(tmp)
    return sum(set_value)

print(f"(exemple) Somme de tout les nombres possibles : {get_sum_number_reachable2(parse_buttons(exemple))}")

with open("input") as f:
    buttons = parse_buttons(f.read().strip().rstrip("\n"))
    sum_reachable_number = get_sum_number_reachable2(buttons)
    print(f"(input part two) Somme de tout les nombres possibles : {sum_reachable_number}") # 39105514