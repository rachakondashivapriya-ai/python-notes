#numpy
import  numpy as np
arr1= np.array([1,2,3,4,5,6])
print(arr1)
arr2= np.array([[1,2,3] ,[4,5,6]]) 
print(arr2) 

# adding in terms of numpy
a=np.array([21,21,21])
b=np.array([21,21,21])
result = a+b
print(result)

# adding in terms of array
 #import array
   # array.array([1,2,3])
#b= array.array([4,5,6])
#result = array.array('i',[a(i)+b(i) for i in range (len(a))])
#print (result)


arr1 = np.array([1,2,3,4,5])
print(arr1.ndim)
arr = np.array([1,2,3])
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)
print(np.zeros(6))
print(np.ones(7))
arr1 = np.array ([10,20,30,40,50])
print(arr1[0])
print (arr1[2:5])


#questions
import  numpy as np
a=int(input("enter number one: "))
b=int (input("enter number two: "))
c=np.array(a)
d=np.array(b)
print (c+d)
print (c-d)
print(c*d)
print(c/d)  
print(c%d)
print(c//d)

import numpy as np 
a=np.array([1,2,3])
b=np.array([2,3,4])
result=a*b
print(result)
  

a=int(input ("enter first number: "))
b=int (input("enter second number :"))
if a==b:
    print("they are equal")
else:
    print("they are not equal")
  
  
  
  
  
import numpy as np
a = np.array([10])
b = np.array([20])
a += b  a
b = a - b  
a -= b  
print("After swapping:")
print("a =", a)
print("b =", b)


#import numpy as np
#array = np.array([1, 2, 3, 4, 5])
#array_sum = np.sum(array)
#array_avg = np.mean(array)
#print("Sum of array elements:", array_sum)
#print("Average of array elements:", array_avg)

















