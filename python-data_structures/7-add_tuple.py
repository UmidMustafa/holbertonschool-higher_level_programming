#!/usr/bin/python3
def add_tuple(tuple_a=(), tuple_b=()):
    new_tuple = []
    if len(tuple_a) > len(tuple_b):
        for i in range(len(tuple_a)):
            if len(tuple_b) - 1 <= i:
                new_tuple.append(tuple_a[i] + tuple_b[i])
            else:
                new_tuple.append(tuple_a[i])
    else:
        for i in range(len(tuple_b)):
            if len(tuple_a) - 1 <= i:
                new_tuple.append(tuple_a[i] + tuple_b[i])
            else:
                new_tuple.append(tuple_b[i])
    new_tuple = tuple(new_tuple)
    return new_tuple
