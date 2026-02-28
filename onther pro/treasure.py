aws = input("choose your way right or lift")
if aws == "right":
    aws2 = input("fire or water")
    if aws2 == "fire":
        aws3 = input("yellow,red or blue")
        if aws3 == "blue":
            print("you win")
        else:
            print("game over")
    else:
        print("game over")
else:
    print("game over")
