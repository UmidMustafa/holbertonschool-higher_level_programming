#!/usr/bin/python3
def print_matrix_integer(matrix=[[]]):
    for row in matrix:
        for i in row:
            if i != 3:
                print("{}".format(z), end=" ")
            else:
                print("{}".format(), end="")
        print()
