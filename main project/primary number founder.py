def primary_checker(number):
    we = True
    for w in range(2,number):
        if number % w == 0:
            we = False
    if we == True:
        print(f"this is a primary number {number}")
    else:
        print(f"this is not a primary number {number} ")






n = int(input("check this number"))
primary_checker(number=n)
