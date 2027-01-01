#!/usr/bin/python3
def only_diff_elements(set_1, set_2):
    new_set = set()
    for i in set_1:
        if i not in set_2:
            new_set.add(i)
    for z in set_2:
        if z not in set_1:
            new_set.add(z)
    return new_set
