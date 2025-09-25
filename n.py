list =[30,-3,5,8,-3]

for i in list:
    if i<0:
     print("skipping the negative number")
     continue
    print (i)


#pass
for number in range(1,4):
   if number ==2:
      pass
   print("Number :", number)


#array
import array
numbers=array.array('f',[1.1,2.9,3.12,4,5,6])
print(numbers)

#indexing
import array
numbers=array.array('i',(9,3,4,5,6))
print(numbers[1])

#slicing
import array
numbers=array.array('i',[1,4,5,6])
print(numbers [::3])


#adding
import array
numbers=array.array('i',(1,2,3,3))
numbers.append(5)
print(numbers)

#insert
import array
numbers=array.array('i',(1,11,4,13,56,78,34,34,34,34,3,4,445,3))
numbers.insert(1,10)
print(numbers)

#remove
#array
import array
numbers=array.array('i',[1,2,3,4,5,6])
numbers.remove(6)
print(numbers)

#array del
import array
numbers=array.array('i',[9,8,7,6,5,4])
del numbers[3]
print(numbers)


































