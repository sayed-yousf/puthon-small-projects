lsitf1 = [12, 123, 214, 412]
lsitf2 = [12.2, 123.123, 12.3, 125.2]
lsitf3 = ["you", "yourself", "myself", "ourselves"]

def lsitfun(lt):
    return lt

print(lsitfun(lsitf1))
print(lsitfun(lsitf2))
print(lsitfun(lsitf3))

def o_it(lit) :
    return lit[2]

print(o_it(lsitf3))
print(o_it(lsitf2))
print(o_it(lsitf1))

def pro(duct) :
    import random
    return duct[2] * random.randint(2,100)

print(pro(lsitf1))

def x(f) :
    hoder = ""

    for q in f :
        hoder += q

    print(hoder)

x(lsitf3)


def y(ww) :
    for q1 in ww :
        print(q1/2)

y(lsitf2)

def t(re) :
    re.insert(15,111132)
    re.append(333)
    re.remove(412)
    print(re)

t(lsitf1)

print(" this form next lesson the second video")

newlist = [1, 2, 3, 4, 5]

def ee(wew) :
    for q2 in wew :
        print(q2)

ee(newlist)