#!/usr/bin/python3
def only_diff_elements(set_1, set_2):
    new_set = set()
    for i in set_1:
        for z in set_2:
            if i == z:
                continue
            else:
                new_set.add(i)
                new_set.add(z)
    return new_set
