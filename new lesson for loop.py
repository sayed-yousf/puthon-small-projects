stringfor = 'yousf'

for name in stringfor :
    print(name)

fors = 'samim'

for na in range(len(fors)) :
    print(fors[na])

forist = [22, 32, 12, 345, 3 ,234, 23]
#gather = []

for two in forist :
    print(two , end="")

ss = [22 , 23, 3, 4, 4, 23]
for three in ss :
    print(three , end="x")


print("break")
dicfor = { 1:22 ,2: 43, 3: 23}
print(dicfor[3])

for bana in dicfor :
    print(str(bana) + " " + str(dicfor[bana]))

flist = [1, 23, 32, 322, 25, 98]
slist = [2, 34, 45, 13, 41, 12]
tlsit = []

for one, second in zip(flist, slist) :
    ddd = one + second
    tlsit.append(ddd)

print(tlsit)

cube = ( "samim", " yousf", " farzad", "mohamad", "emran")

for baba in range(len(cube)-1) :
    print(cube[baba])
else:
    print(cube[4])

for mana in range(len(cube)) :
    if mana < 3 :
        print(cube[mana])
    else:
        break
else:
    print(cube[3])
