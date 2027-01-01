#!/usr/bin/python3
def simple_delete(a_dictionary, key=""):
    if key not in a_dictionary:
        return a_dictionary
    new_dictionary = {}
    for i in a_dictionary:
        if i == key:
            continue
        else:
            new_dictionary[i] = a_dictionary[i]
    return new_dictionary
