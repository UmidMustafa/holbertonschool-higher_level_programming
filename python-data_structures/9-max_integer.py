#!/usr/bin/python3
def max_integer(my_list=[]):
    if my_list is []:
        return None
    else:
        biggest_value = my_list[0]
        for i in range(1, len(my_list)):
            if my_list[i] > biggest_value:
                biggest_value = my_list[i]
        return biggest_value
