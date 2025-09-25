#list
fruits =['Apple','Banana', 'tomato', 'tomato','apple']
print(fruits)


#adding an element
fruits =['Apple','Banana', 'tomato']
fruits.append('grapes')
print(fruits)

fruits


#remove an element
fruits =['Apple','Banana', 'tomato']
fruits.remove ('tomato')
print(fruits)



# changing an element
fruits =['Apple','Banana', 'tomato']
fruits[0]='banana'
fruits[2]='banana'
print(fruits)



# acess the element
fruits =['Apple','Banana', 'tomato']
print(fruits[0])
print(fruits[2])


#sort= it shows in ascending order
numbers =[9,8,7,6]
numbers.sort()
print (numbers)


#tuple
dimensions =('10',20,30)
print (dimensions)
 

#acess elements
colors =('red','blue','green','yellow','black')
print(colors [4])



#list to check if an element exists
color = ['yellow','pink','red']
if 'yellow' in color:
    print("yellow is there in color")
else:
    print("yellow is not in the color")


# tuple to check if an element exists
color = ('yellow','pink','red')
if 'gold' in color:
    print("gold is there in color")
else:
    print("gold is not in the color")


#tuple indexin
fruits = ('apple','banana','mango','grapes','orange')
print(fruits[0])
print(fruits[2])
print(fruits[-1])

#slicing
fruits = ('apple','banana','mango','grapes','orange')
print(fruits [1:3])
print(fruits[::-1])
print(fruits[::4])
print(fruits[:3])
print(fruits[-1::])

#count method.
numbers= (1,2,1,1,3,2,1,2)
count_1 =numbers.count(1)
print(count_1)


#indexing
fruits = ('apple','banana','mango','orange')
index_orange=fruits.index('orange')
print(index_orange)

#set
unique_numbers ={1,2,3,4,2,1,5,9,6}
print(unique_numbers)

#add
unique_numbers.add(7)
print(unique_numbers)

#remove
unique_numbers.remove(9)
print(unique_numbers)


#dictionary
student ={
'name':'kookie',
'age':'28',
'grade':'A'
}

print(student)

#add key value
student['coarse'] ='singer'
print(student)

#list to tuple
my_list=[1,2,3,4]
my_tuple=tuple(my_list)
print(my_tuple)
print(type(my_tuple))


#tuple to list
my_tuple=(5,6,7)
my_list=list(my_tuple)
print(my_list)
print(type( my_list))

#list to set
my_list=[1,2,2,3,3,4]
my_set=set(my_list)
print(my_set)
print(type(my_set))

#set to list
my_set={9,8,7,6,}
my_list=list(my_set)
print(my_list)
print(type(my_list))

#dictionary to list of keys
student={'name':'john','age':'20','grade':'A'}
keys_list=list(student.keys())
print(keys_list)

#dictionary to list of values
student={'name':'john','age':'20','grade':'A'}
values_list=list(student.values())
print(values_list)


#dictionary to list of items
student={'name':'john','age':'20','grade':'A'}
items_list=list(student.items())
print(items_list)


#import numpy as np
#array = np.array([1, 2, 3, 4, 5])
#array_sum = np.sum(array)
#array_avg = np.mean(array)
#print("Sum of array elements:", array_sum)
#print("Average of array elements:", array_avg)

