import sys

order = int(input("plaese inter your drink (1,2 and 3"))

if order == 1:
    disprice = 1.00
elif order == 2:
    disprice = 2.50
elif order == 3:
    disprice = 2.50
else:
    sys.exit("try again")

quarters = int(input("Enter the number of quarters as an integer."))
dimes = int(input("Enter the number of dimes as an integer."))
nickels = int(input("Enter the number of nickels as an integer."))
pennies = int(input("Enter the number of pennies as an integer."))

total = quarters * .25 + dimes * .10 + nickels * .05 + pennies * .01
print("your changes is $"+"%.2f"%(total-disprice) + "have a nice day")
