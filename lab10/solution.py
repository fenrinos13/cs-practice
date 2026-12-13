import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(
    matrix: list[list[float]], row_start: int, row_stop: int,
    column_start: int, column_stop: int,
) -> list[list[float]]:
    return np.asarray(matrix)[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(
    matrix: list[list[float]], row_start: int, row_stop: int,
    column_start: int, column_stop: int, value: float,
) -> list[list[float]]:
    table = np.asarray(matrix)
    dtype = np.result_type(table.dtype, type(value))
    result = table.astype(dtype, copy=False).copy()
    result[row_start:row_stop, column_start:column_stop] = value
    return result.tolist()


def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    return (np.asarray(matrix) @ np.asarray(vector)).tolist()


def matrix_multiply(
    left: list[list[float]], right: list[list[float]],
) -> list[list[float]]:
    return (np.asarray(left) @ np.asarray(right)).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    return np.asarray(matrix).T.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    return np.linalg.solve(matrix, vector).round(6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    return np.asarray(tensor).mean(axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    delta = np.asarray(first, dtype=float) - np.asarray(second, dtype=float)
    return round(float(np.linalg.norm(delta)), 6)
