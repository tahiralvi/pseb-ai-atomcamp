import numpy as np

# 1. Stop only (starts at 0, step is 1)
# np.arange(50)
# Output: array([0, 1, 2, 3, 4])
print(np.arange(50))

# 2. Start and stop
print(np.arange(2, 7))
# Output: array([2, 3, 4, 5, 6])

# 3. Start, stop, and step
print(np.arange(0, 10, 2))
# Output: array([0, 2, 4, 6, 8])

# 4. Negative step (counting down)
print(np.arange(10, 2, -2))
# Output: array([10, 8, 6, 4])

# 5. Floating-point step
print(np.arange(0, 1, 0.2))
# Output: array([0. , 0.2, 0.4, 0.6, 0.8])