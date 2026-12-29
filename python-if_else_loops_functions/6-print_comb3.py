#!/usr/bin/python3
for i in range(10):
    for z in range(i + 1, 10):
        if i == 8 and z == 9:
            print("{}{}".format(i, z))
        else:
            print("{}{}".format(i, z), end=", ")
