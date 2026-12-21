import numpy as np

#ones in numpy

# 1. Create a 1D array of 4 floats (default)
a = np.ones(4)
# Output: array([1., 1., 1., 1.])
#print(a)

# 2. Create a 2x3 matrix of integers
b = np.ones((2, 3), dtype=int)
# Output: array([[1, 1, 1],
#                [1, 1, 1]])
#print(b)

# 3. Create a 3D array (2 blocks, 2 rows, 2 columns)
c = np.ones((2, 2, 2))
print(c)