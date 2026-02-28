print("wel come to the love calculator")
name1 = input("enter the frist name\n")
name2 = input("enter the frist name")
name3 = name1 + name2

print(name3)

a= 0
b = 0
name3.lower()
a = name3.count("t")
a += name3.count("r")
a += name3.count("u")
a += name3.count("e")
print(a)


b = name3.count("l")
b += name3.count("o")
b += name3.count("v")
b += name3.count("e")
print(b)
total = str(a)+str(b)
print(total)

if 10>int(total) or  int(total)>90:
    print(f"your score is {total},you gi toggether like coke nad montos ")
elif 40 <= int(total)<= 50 :
    print(f"your score is {total},you are alright together")
else:
    print(f"you are score is {total}")