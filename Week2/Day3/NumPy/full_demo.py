import numpy as np

# 1. Create a 1D array of length 4 filled with 7
arr_1d = np.full(4, 7)
# Output: array([7, 7, 7, 7])
#print(arr_1d)

# 2. Create a 2x3 matrix filled with 3.14
arr_2d = np.full((2, 3), 3.14)
# Output:
# array([[3.14, 3.14, 3.14],
#        [3.14, 3.14, 3.14]])
#print(arr_2d)

# 3. Specify an explicit data type (e.g., float instead of int)
arr_float = np.full((2, 2), 5, dtype=float)
# Output:
# array([[5., 5.],
#        [5., 5.]])

# print(arr_float)

# 4. Fill with booleans or strings
arr_bool = np.full(3, True)
# Output: array([ True,  True,  True])
print(arr_bool)