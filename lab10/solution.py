import numpy as np


def make_table(rows, columns):
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    arr = np.array(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(
    matrix, row_start, row_stop, column_start, column_stop, value
):
    arr = np.array(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

def matrix_vector_product(matrix, vector):
    a = np.array(matrix)
    b = np.array(vector)
    return (a @ b).tolist()


def matrix_multiply(left, right):
    a = np.array(left)
    b = np.array(right)
    return (a @ b).tolist()


def transpose_matrix(matrix):
    arr = np.array(matrix)
    return arr.T.tolist()