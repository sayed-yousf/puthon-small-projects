the_num = input("the all student number ").split( )
for inte in range(0,len(the_num)):
    the_num[inte] = int(the_num[inte])
print(the_num)

h_num = 0
for num1 in the_num:
    if h_num <num1:
        h_num = num1

print(f"the heightest number is {h_num}")






