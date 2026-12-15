import numpy as np


def make_table(rows, columns):
    numbers = np.arange(rows * columns)
    table = numbers.reshape(rows, columns)
    return table.tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    table = np.asarray(matrix)
    part = table[row_start:row_stop, column_start:column_stop]
    return part.tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    table = np.asarray(matrix)
    number_type = np.result_type(table.dtype, type(value))
    table = table.astype(number_type)
    table[row_start:row_stop, column_start:column_stop] = value
    return table.tolist()


def matrix_vector_product(matrix, vector):
    result = np.matmul(matrix, vector)
    return result.tolist()


def matrix_multiply(left, right):
    result = np.matmul(left, right)
    return result.tolist()


def transpose_matrix(matrix):
    result = np.transpose(matrix)
    return result.tolist()


def solve_system(matrix, vector):
    solution = np.linalg.solve(matrix, vector)
    return solution.round(6).tolist()


def tensor_channel_mean(tensor):
    averages = np.mean(tensor, axis=-1)
    return averages.tolist()


def point_distance(first, second):
    delta = np.asarray(first, dtype=float) - second
    distance = np.linalg.norm(delta)
    return round(float(distance), 6)
