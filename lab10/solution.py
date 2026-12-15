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


if __name__ == "__main__":
    print("Таблица 2 × 3:", make_table(2, 3))

    matrix = [[1, 2, 3], [4, 5, 6]]
    print("Последние два столбца:", rectangle(matrix, 0, 2, 1, 3))
    print("Замена первого столбца:", replace_rectangle(matrix, 0, 2, 0, 1, 2.5))

    print("Матрица на вектор:", matrix_vector_product([[1, 2], [3, 4]], [5, 6]))
    print("Произведение матриц:", matrix_multiply([[2, 3]], [[1, 4], [2, 5]]))
    print("Транспонированная матрица:", transpose_matrix([[7, 8, 9], [1, 2, 3]]))

    # x + y = 5, x - y = 1
    print("Решение системы [x, y]:", solve_system([[1, 1], [1, -1]], [5, 1]))
    print("Средние по каналам:", tensor_channel_mean([[[3, 6, 9], [10, 20, 30]]]))
    print("Расстояние между точками:", point_distance([1, 2], [4, 6]))
