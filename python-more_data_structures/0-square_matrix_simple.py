#!/usr/bin/python3
def square_matrix_simple(matrix=[]):
    new_matrix = []
    for row in range(len(matrix)):
        new_row = []
        for column in matrix[row]:
            element = column ** 2
            new_row.append(element)
        new_matrix.append(new_row)
    return new_matrix

