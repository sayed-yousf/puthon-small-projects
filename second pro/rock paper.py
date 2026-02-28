import random
chiese = str(input("enter 1 for rock ,2 for paper and 3 for sicesser"))
#from random import *
#ch = random.randint(1,3)
ch1 = ["rock","ppr","sic"]
ch3 = random.choice(ch1)
print(ch3)
#if (chiese == 1) and (ch3== "rock") :
 #   print("it is draw")
#elif (chiese == 1) and (ch3== "") :


if chiese == "1":
    if ch3 == "rock":
        print('draw')
    elif ch3 == "ppr":
        print("lose")
    elif ch3 == "sic":
        print("win")
elif chiese == "2":
    if ch3 == "rock":
        print('win')
    elif ch3 == "ppr":
        print("draw")
    elif ch3 == "sic":
        print("lose")
elif chiese == "3":
    if ch3 == "rock":
        print('lose')
    elif ch3 == "ppr":
        print("win")
    elif ch3 == "sic":
        print("draw")



    else:
        print("wrong keys")