import numpy as np

#lists can take anything, arrays can only take numbers

"""
numbers_list = [2, 4, 5, 6, 7]
print(type(numbers_list))

numbers_array = np.array(numbers_list)
print(type(numbers_array))

zero_array = np.zeros(5)
print(zero_array)

ones_array = np.ones(5)
print(ones_array)

float_array = np.array([1,2,3,4,5,6], dtype="f")
print(float_array)

twod_array = np.array([[2,3,4], [5,6,7]])
print(twod_array)

uneven_array = np.array([[4,3,5,6], [5,6,7]])
print(uneven_array) 

twod_array = np.array([[2,3,4], [5,6,7], [1,2,4]])
print(twod_array.shape)
print(twod_array.ndim)
print(twod_array.size)
print(twod_array.nbytes)

century_array = np.arange(-100, 101)
print(century_array)

even_array = np.arange(-10, 101, 2)
print(even_array)

rand_array = np.random.permutation(np.arange(1, 51))
print(rand_array)

ten_array = np.random.randint(1,10)
print(ten_array)

specified_array = np.random.rand(3, 4)
print(specified_array)

oned_array = np.array([2,3,4,5,6,6,7,8,8,9])
twod_array = oned_array.reshape(5,2)
print(twod_array)

oned_array = np.arange(1,37)
twod_array = oned_array.reshape(12, 3)
print(twod_array)

unsorted_array = np.random.permutation(np.arange(1,21))
sorted_array = np.sort(unsorted_array)
print(sorted_array)
"""

# array slicing
array = np.array([1,2,3,4,5,6,7,8,9]) 
print(array[2:8])