#map ()
def square(x):
   return x*x
number =[1,2,3,4,5]
square =list(map(square,number))
print(square)

#filter
def is_even(x):
   return x%2==0
numbers =[1,2,3,4,5,6]
even_numbers =list(filter(is_even,numbers))
print(even_numbers)

#reduce
from functools import reduce
def add(x,y):
   return x+y
numbers =[1,2,3,4,5,6,7 ,8,9,9,9,9,9,]
sum_numbers= reduce(add,numbers)
print(sum_numbers)

import  numpy as np
arr1= np.array([1,2,3,4,5,6])
print(arr1)
arr2= np.array([[1,2,3] ,[4,5,6]]) 
print(arr2) 

a=np.array([21,21,21])
b=np.array([21,21,21])
result = a+b
print(result)



































































































































































































































