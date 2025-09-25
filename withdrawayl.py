balance = int(input("please write down your account balance"))
withdraw  = int (input(" please enter the amount that you withdrawl from account"))
if withdraw > balance:
    print("Insufficent balance")
elif withdraw  % 100 !=0:
     print (f"enter amount as multiple of 100.")
else :
     withdraw  =- balance
     print ("Transaction succesfull !")
     print("Remaining balance =" , balance)


     
