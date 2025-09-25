#function
def greet_user(name) :
    print("hello,",name)
greet_user("pinky")

#postion argument
def add(a,b):
    print("sum is :",a+b)
add(25,25)

#key word
def introduce(name,age):
    print(f"my name is {name} and i am {age} year old")
introduce(age = 18,name ="pinky")

#default arguments
def greet(name="stars"):
    print("hello," ,name)
greet()
greet("kookie")    

#multiply
n1=int(input("first number: "))
n2=int (input("enter the second number : "))




def mul_numbers(a,b):
    return a*b
result= mul_numbers(n1,n2)
print(result)





n=int(input("enter number"))
def is_even(num):
   if num%2==0:
    print("even")
   else:
      print("odd")
is_even(n)





n1=int(input("enter your number"))    
def factorial(n):
   result =1
   for i in range (1,n+1):
      result *=i
   return result 
print(factorial (n1))




n1=int(input("enter first number : "))
n2=int(input("enter second number : "))
n3=int(input("enter third number : "))
def largest_of_three(a,b,c) :
   if a>=b and a>=c:
      return a 
   elif b>=a and b>=c:
      return b
   else:
      return c
print(largest_of_three(n1,n2,n3))






str=input("enter string")
def reverse_string(s):
   return s[::-1]
print(reverse_string(str))




word = (input("enter word : "))
def count_vowels(word):
   vowels ="aeiouAEIOU"
   count=0
   for char in word:
      if char in vowels :
        count +=1
   return count
print(count_vowels(word))





def square(x):
   return x*x
number =[1,2,3,4,5]
square =list(map(square,number))
print('square')
