#!/usr/bin/python3
def no_c(my_string):
    result = ""
    for i in my_string:
        if i in ["C", "c"]:
            continue
        else:
            result += i
    return result
