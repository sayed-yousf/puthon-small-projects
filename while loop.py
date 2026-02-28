loopval = 1

while loopval < 10 :
    print("(should not use a break statement) ")
    print(loopval)
    loopval += 2

loopval1 = 1
looplist = []

while loopval1 < 5 :
    #print("sfsff")
    looplist.append(loopval1)
    loopval1 += 1

print(looplist)

loopval2 = 1

while True:
    loopval2 += 1
    print(loopval2)
    if loopval2 >= 7 :
        break

fruit = input("what is my favorite fruit .")

while fruit != "apple":
    print(fruit + "  your guess is wrong")
    fruit = input("what is my favorite fruit .")
else:
    print("that is correct " + fruit + " my favorite fruit")


from random import randint

guessnum = randint(1,2)
print(guessnum)
enternum = input("guess the numbers")

while enternum != guessnum :
    print(" your guess is wrong .")
    enternum = input("guess the number")
else:
    print("that is correct"+ guessnum + "is the right number .")

