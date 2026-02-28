import sys

order= int(input("inter your order as integer. (1,2 and 3)"))
if order==1 :
    disprice =1.00
    #print("cola price is : 1.00$")
elif order==2 :
    disprice = 1.50
elif order==3 :
    disprice = 2.00
else:
    sys.exit("please try again")

quarters = int(input("Enter the number of quarters as an integer."))
dimes = int(input("Enter the number of dimes as an integer."))
nickels = int(input("Enter the number of nickels as an integer."))
pennies = int(input("Enter the number of pennies as an integer."))

total = quarters * .25 + dimes * .10 + nickels * .05 + pennies * 0.01
changes = total-disprice

if total >= disprice:
    print("your changes is $"+ "%.2f"%(total-disprice)+"have a nice day")
else:
    sys.exit("sorry you do not have enough money.")