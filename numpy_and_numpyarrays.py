#1D array
import numpy as np
arr1=np.array([1,2,3,4,5])
print(arr1)

#2D array
arr2=np.array([[1,2,3],[4,5,6]])
print(arr2)

# adding 2 arrays
import array
a= array.array('i',[1,2,3])
b= array.array('i',[4,5,6])

# using numpy array (vectorized)
import numpy as np
a=np.array([1,2,3])
b=np.array([4,5,6])
result=a+b
print(result)

#methods and operations in numpy arrays
# A. Basic array information
arr=np.array([1,2,3,4,5])
print(arr.ndim)   #return the no. of dimension of array

print(arr.shape)   #return a tuple showing the size of array in each dimension
print(arr.size)    #return total no. of elements in array
print(arr.dtype)   #return the data type of elements in array

# B. Creating array with numpy
import numpy as np
print(np.zeros(5))
print(np.ones(5))

# C. Indexing and Slicing
arr=np.array([10,20,30,40,50])
print(arr[0])
print(arr[-1])
print(arr[1:4])
