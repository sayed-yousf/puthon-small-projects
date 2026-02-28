from random import randint

guessnum = randint(1,2)
print(guessnum)
listnum = [1, 2, 4, 5, 546]
enternum = input("guess the numbers")

while enternum != listnum :
    print(" your guess is wrong .")
    #print(guessnum)
    enternum = input("guess the numbers")

# enternum = input("guess the number")
else:
    print("that is correct"+ guessnum + "is the right number .")