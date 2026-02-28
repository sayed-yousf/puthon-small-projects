for new in range(1,101):
    if (new % 3)==0:
        print("fezz")
    elif (new % 5)==0:
        print('bezz')
    elif new % 3 ==0 and new % 5 == 0:
        print("fezzbezz")
    else:
        print(new)
