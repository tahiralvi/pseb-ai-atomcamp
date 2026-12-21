import numpy as np

# 1D array of 5 floats (default)
arr_1d = np.zeros(5)
# Output: array([0., 0., 0., 0., 0.])
# print(arr_1d)

# 2D array (2 rows, 3 columns) of integers
arr_2d = np.zeros((2, 6), dtype=int)
# Output: array([[0, 0, 0],
#                [0, 0, 0]])
#print(arr_2d)

# 3D array (2 blocks, 2 rows, 2 columns)
arr_3d = np.zeros((2, 2, 2))
print(arr_3d)

