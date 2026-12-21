import numpy as np

# 0D array (scalar)
arr_0d = np.array(42)
print(arr_0d.ndim)  # Output: 0

# 1D array (vector)
arr_1d = np.array([1, 2, 3])
print(arr_1d.ndim)  # Output: 1

# 2D array (matrix)
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
print(arr_2d.ndim)  # Output: 2

# 3D array (tensor)
arr_3d = np.zeros((2, 3, 4))
print(arr_3d.ndim)  # Output: 3

# Using np.ndim() directly on a Python list
print(np.ndim([[1, 2], [3, 4]]))  # Output: 2