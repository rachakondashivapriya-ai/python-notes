#sum of prime numbers
total = 0 #to store sum

for num in range (100,500) :
    if num >1:
        is_prime = True
        for i in range (2, int ( num**0.5) + 1):
         if num %i == 0 :
            is_prime = False
            break
        if is_prime:
            total += num

print ("sum of the prime numbers between 100 and 5010 is : ", total)            





import array
numbers=array.array('f',[5,10,15,20,25,30])
total_sum = sum(numbers)
print("sum :", total_sum)
array = [1, 2, 3, 4, 5]
average = sum(" average_numbers")   # Calculate the average
print(f"The average is: {average}")



