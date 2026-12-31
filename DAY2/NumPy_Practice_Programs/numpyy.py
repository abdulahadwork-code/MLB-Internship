#Create 1D and 2D arrays.
import numpy as np 
a1=np.array([10,20,30,40])
a2=np.array([[1,2,3],[4,5,6]])

#Perform arithmetic operations on arrays.

# performing arithematic operations on 1D array 
print("addition of 1D array: ",a1+10)
print("subtraction of 1D array: ",a1-10)
print("multiplication of 1D array: ",a1*10)
print("division of 1D array: ",a1/10)
# performing arithematic operations on 2D array
print("addition of 1D array: ",a2+2)
print("subtraction of 1D array: ",a2-2)
print("multiplication of 1D array: ",a2*2)
print("division of 1D array: ",a2/2)

#Find the maximum, minimum, mean, and sum of an array.
print("max of array", a2.max())
print("min of array", a2.min())
print("mean of array", a2.mean())
print("sum of array", a2.sum())

#Reshape arrays into different dimensions.
new_array = a2.reshape(3,2)
print("new 3,2 array: ", new_array)
second_new_array = a2.reshape (6,1)
print("second new array", second_new_array)

#Slice and index arrays.
print ("indexing 1D array", a1[0], a1[1])
print ("indexing 2D array", a2[0,2])

sliced_1D= a1[0:3]
print("sliced 1D array", sliced_1D)

sliced_2D= a2[0:1,0:2]
print("sliced 2D array", sliced_2D)

