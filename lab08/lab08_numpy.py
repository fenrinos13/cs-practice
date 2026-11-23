import numpy as np

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)
print(hours, hours.shape, hours.ndim, hours.size, hours.dtype)
print()

print(hours[2], hours[-1], hours[2:6], hours[::2], hours[::-1])
print()

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])
print(temperatures.shape, temperatures.ndim, temperatures.size)
print(temperatures[1, 2])
print(temperatures[0])
print(temperatures[:, -1])
print(temperatures[:2, 1:])
print(temperatures[:2, 1:3])
print()

matrix = np.arange(1, 26).reshape(5, 5)
print(matrix[:3], matrix[:3].shape)
print(matrix[3:], matrix[3:].shape)
print(matrix[:, :2], matrix[:, :2].shape)
print(matrix[1:4, 2:5], matrix[1:4, 2:5].shape)
print(matrix[3:, 3:], matrix[3:, 3:].shape)
print()

vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

changed_hours = hours.copy()
# .copy() создает новый массив, иначе изменился бы и исходный hours.
changed_hours[2:5] = 99
changed_hours[::2] = -1
print(changed_hours)
print(hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print(changed_matrix)
print(matrix)
print()

numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T
print(numbers.shape, table.shape, transposed.shape)
# 3 * 4 = 12 (совпадает с числом элементов), а 5 * 3 = 15 (не совпадает, будет ошибка).
print()