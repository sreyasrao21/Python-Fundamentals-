'''
numpy->numerical python
used for working efficiently with numbers
numpy is primarily written c, so its fast and uses less memory
python lists uses pointers poinint to each memory space, whereas numpy array uses a contigous block of memory to store the elements

'''
# numpy arrays are mutable, they can be altered

import numpy as np
arr = np.array([1,2,3,4,5])
# print(type(arr)) returns ndarray as its type, ndarray stands for n dimension array
# print(arr.dtype)
# print(arr.shape) # returns size of each dimension, since current array has only 1 dimension (5,) is returned
# print(arr.size) #if only size is required
# print(arr.ndim) #number of dimensions, if only dimension count is required
# arr = arr * 5
# print(*arr)

arr1 = np.zeros(5) # returns [0 0 0 0 0]
arr2 = np.ones(5) # returns [1 1 1 1 1]
arr3 = np.arange(5) # returns [1 2 3 4 5]
arr4 = np.arange(1,6) # returns [1 2 3 4 5]
arr5 = np.arange(1,11,2) # returns [1 3 5 7 9]

# 2D numpy arrays
mat1 = np.array([
    [1,2,3],
    [4,5,6]
])
# print(mat1)
# print(mat1.shape) # returns (row, column)
# print(mat1.size) # returns total number of elements in the array
# print(mat1.ndim)
np.zeros((2,3)) # returns a 2x3 matrix filled with 0
np.ones((2,3)) # returns a 2x3 matrix filled with 1
np.full((2,3),7)# returns a 2x3 matrix filled with 7
np.eye(4) # returns a 4x4 identity matrix, used mostly in mathematics and ml

#3D numpy arrays
# similar to 2D arrays, always the shape starts giving size from the outermost shell to innermost shell

# slicing is same as slicing in lists

#Tricks
arr = np.array([10,20,30,40,50])
arr[arr>20] # returns elements having value greater than 20

#indexing
#in 1D array
arr[0]

#in 2D array
# mat1[x][y] will also give the same result, but its computationally expensive than mat1[x,y]
#because mat1[x] first creates a view of the x'th row, from this the y'th element is indexed, whereas mat1[x,y] directly indexes
mat1[0,2] #note its not mat1[x][y] rather it is mat1[x,y]

#similarly in a 3d array indexing => cube[x,y,z]

#slicing
# start : stop : step
arr[:4] #first four
arr[3:] #start from index 3 till the end
arr[0:3] #elements having index 0,1,2
arr[::2]#all even index elements 0, 2, 4, 6, ...

# slicing in 2D array
# mat[row_start:row_stop:row_step, column_start:column_stop:column_step]
mat1[0] #returns entire 0th row
mat1[0,:] #: means all columns in the 0th row same as arr[0]
mat1[:,1] #returns entire 1st column

# array operations
a = np.array([1,2,3])
b = np.array([2,3,4])
c = a+b # instead of performing a loop operation, a+b, directly adds all the elements
# either the size should be same, or else one of them should be of size 1, for broadcasting to be applied or else python throws error
# broadcasting: [1,2,3] + [10] = [11,12,13]

c = a*b # this is not cross product, it is element wise product 

# array operations for 2d mat
mat1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
mat2 = np.array([[1,2,3],[4,5,6],[7,8,9]])
res_mat = mat1 * mat2 # element wise product
res_mat = mat1 @ mat2 # returns cross product where in c1 == r2
res_mat = np.dot(mat1,mat2) # matrix multiplication, same as mat1 @ mat2

#comparisons
res_arr = arr > 3 # returns a boolean array [1,2,3,4,5]=>[False, False, False, True, True]
arr[arr>3] # returns all elements greater than 3
arr[(arr>3) & (arr<5)] # we cannot use "and" keyword, we have to use &, also numpy doesn't support conditional chaining
np.sqrt(arr) # returns the array as a sq root


#Broadcasting
# allows operations between arrays having different shapes by automatically streching the dimensions
#It does NOT physically copy data most of the time — it pretends to expand it.
# [1,2,3] + 10 => np converts it to [1,2,3] + [10,10,10]=>[11,12,13]

#Broadcasting for higher order dimensions
#only 2 rules:
# rule 1: dimension should be same
# rule 2: dimension of any of them should equal to 1
# else ERROR
#step1: convert the dimensions with respect to the highest order dimension in the equation
# ex : arr = np.array([1,2,3]) shape = (3,) , mat = np.array([[1],[2],[3]]) shape = (3,1)
# so first normalize the arr shape it becomes => (1,3)
# now we have to add the matrices (1,3) + (3,1)
# final dimension becomes (3,3)

#axis-> gives direction to np.array operations
#mat = [[1,2,3],[4,5,6]]
# np.sum(mat,axis = 0)-> reduce based on rows, so add column wise => [5,7,9]
# np.sum(mat, axis = 1)-> reduce based on columns , so add row wise => [6, 15]
# keepdims -> maintains the dimensionallity

#np.sum(mat,axis = 1) => [6,15]
#np.sum(mat,axis = 1, keepdims = True) => [[6],[15]]

#RESHAPING ARRAYS
# ml requires us to reshape data, that's why this feature exists in numpy
# How reshaping works
# conceptually flatten out the matrix, i.e. form a 1D array
# then based on this array, fill row by row in the new matrix
# to use reshape, we must ensure that the number of elements of the new matrix are equal in number with the original array

arr = np.array([1,2,3,4,5,6])
arr1 = arr.reshape(2,3) # returns a 2x3 matrix filled with the arr elements, arr doesn't get altered
arr2 = arr.reshape(6,1) # column vector
arr3 = arr.reshape(1,6) # row vector

# numpy lets us set exactly one -1, i.e. np automatically calculates the value of one dimension where -1 is placed in reshape
arr2 = arr.reshape(-1,1)#column vector, np infers and changes -1 to 6
arr4 = arr.reshape(3,-1)

# resize modifies the original data, whereas reshape creates and returns a new array

arr5 = arr.flatten() #flattens and returns the 1d array, flattened row by row, slow operation

arr6 = arr.ravel() # same flatten, but the original list gets changed and also this is a fast operation

arr7 = arr.reshape(-1) #acts similar to ravel, returns a view usually

arr.T # returns the transpose of the matrix
np.transpose(arr) #returns the transpose

#vectorised functions for numpy arrays
def f(x) :
    return x**2 + 2
arr = np.array([1,2,3])
res = f(arr)