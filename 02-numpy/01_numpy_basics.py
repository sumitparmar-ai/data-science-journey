import numpy as np

# Sab ones ka 2x4 array banao.
# 10 se 50 tak ka array banao, step 5 ka (arange).
# 0 aur 1 ke beech 5 equally spaced numbers banao (linspace).
# [ ] 3x3 zeros
# [ ] 2x4 ones
# [ ] 10 se 50, step 5 (aapne ye pooch liya, code chalake commit karna baaki)
# [ ] linspace wala array
# [ ] reshape (1D se 3x4)
# [ ] shape, ndim, dtype print karna
# [ ] Array mein 3 jodna bina loop ke
# [ ] sum, mean, max, min
# [ ] 3x3 matrix ka diagonal, ek row, ek column

# Q1.0 se 9 tak ka 1D array banao.
arr = np.arange(10)
print(arr)

# Q2.Sab zeros ka 3x3 array banao.
arr = np.zeros((3,3))
print(arr)

# Q3.10 se 50 tak ka array banao, step 5 ka (arange).
arr = np.arange(10,51,5)
print(arr)

# Q4.0 aur 1 ke beech 5 equally spaced numbers banao (linspace).
arr = np.linspace(0,1,5)
print(arr)

# Q5. reshape (1D se 3x4)
arr = np.arange(12).reshape(3,4)
print(arr)

# Q6. shape, ndim, dtype print karna
print("Shape:", arr.shape)
print("Number of dimensions:", arr.ndim)
print("Data type:", arr.dtype)

# Q7. Array mein 3 jodna bina loop ke
arr = arr + 3
print(arr)

# Q8. sum, mean, max, min
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Max:", np.max(arr))
print("Min:", np.min(arr))

# Q9. 3x3 matrix ka diagonal, ek row, ek column
arr = np.arange(9).reshape(3,3)
print(arr)
print(arr[0])
print(arr[:,1])
print(arr[:,0])

# Reshaping array
arr = np.random.randint(0, 10, size=(3,6))
print(arr)

arr = arr.reshape(6,3)
print(arr) #for fixed shape only (3,6) to (6,3) is possible, but not (3,4) to (4,3) or (2,5) to (5,2)

# Swapping axes
arr = np.random.randint(0, 10, size=(2,3,4))
print(arr)
arr = arr.swapaxes(0,2)
print(arr)

# Vectorization
arr = np.arange(10)
print(arr)
arr = arr*2
print(arr)

# Broadcasting
arr1 = np.array([10,20,30])
arr2 = np.array([2,2,2])
arr1 * arr2
print(arr1 * arr2)

grid = np.ones((3, 4))
print(grid)
row = np.array([1, 2, 3, 4])
print(grid + row)  # row is applied to every row of grid

# Aggregation functions
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.mean()) # Mean
print(np.median(arr)) # Median
print(arr.std()) # Standard Deviation
print(arr.var()) # Variance
print(arr.sum()) # Sum
print(arr.min()) # Minimum
print(arr.max()) # Maximum
print(arr.argmin()) # Index of Minimum
print(arr.argmax()) # Index of Maximum
print(np.quantile(arr, 0.5)) # Quantile gives the value on the basis of decimal values
print(np.percentile(arr, 100)) # Percentile gives the value on the basis of percentage values
print(np.unique(arr)) # Unique values in the array
print(np.sort(arr)) # Sort the array
print(np.count_nonzero(arr)) # Count of non-zero elements
print(arr.mean(axis=1)) # Mean along axis 1 

# Universal functions
a = np.array([1,2,3,4])
b = np.array([5,6,7,8])
print(np.add(a,b)) # Addition
print(np.subtract(a,b)) # Subtraction
print(np.multiply(a,b)) # Multiplication
print(np.divide(a,b)) # Division
print(np.sqrt(a)) # Square root
print(np.exp(a)) # Exponential
print(np.log(a)) # Natural logarithm
print(np.sin(a)) # Sine
print(np.cos(a)) # Cosine
print(np.tan(a)) # Tangent