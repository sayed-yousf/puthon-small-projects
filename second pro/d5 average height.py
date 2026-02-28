std_h = input("input the list of std hieght").split()
print(std_h)

for n in range(0,len(std_h)):
    std_h[n]=int(std_h[n])

sum1 = 0
for we in std_h:
    sum1 += we

num1 = 0
for new in std_h:
    num1 += 1

avg_h = sum1/num1
print(f"your country average height is {avg_h}")


