import numpy as np

# array of integers
arr = np.array([1, 2, 3, 4, 5])

print(arr)

# arrays of names
arrNames = np.array(["Ali", "Ahmad", "Asad", "Ayesha", "Asghar"])

print(arrNames)

# Use a tuple to create a NumPy array:


arrTuple = np.array((1, 2, 3, 4, 5))

print(arrTuple)

#Create a 1-D array containing the values 1,2,3,4,5:

arr1D = np.array([1, 2, 3, 4, 5])

print("1-D Array: ", arr1D)

#Create a 2-D array containing two arrays with the values 1,2,3 and 4,5,6:

arr2D = np.array([[1, 2, 3], [4, 5, 6]])

print("2-D Array", arr2D)


#Create a 3-D array with two 2-D arrays, both containing two arrays with the values 1,2,3 and 4,5,6:

arr3d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

print("3-D Array:", arr3d)
