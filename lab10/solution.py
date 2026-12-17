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


def solve_system(matrix, vector):
    a = np.array(matrix)
    b = np.array(vector)
    result = np.linalg.solve(a, b)
    return np.round(result, 6).tolist()


def tensor_channel_mean(tensor):
    arr = np.array(tensor)
    return arr.mean(axis=-1).tolist()


def point_distance(first, second):
    a = np.array(first)
    b = np.array(second)
    dist = np.linalg.norm(a - b)
    return round(float(dist), 6)