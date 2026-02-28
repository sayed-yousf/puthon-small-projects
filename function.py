def giver(a, b):
    c = a + b
    return c

def taker(d , e):
    f = 2*d
    output1 = giver(f,e)
    return output1

print(taker(1, 5))


def  fun1():
    print("what is your problem")
varq = 5
def fun2(p1) :
    print(p1)

fun1()
fun2(varq)

varq1 = 2
varq2 = 3
varq3 = 23
#print(varq1,varq2,varq3)

def fun3(e1,e2):
    e3 = e1-e2
    print(e3)

def fun4(w1,w2,w3):
    print(w1 * w2 * w3)

fun3(varq1,varq2)

fun4(varq3, varq2, varq1)

v1, v2, v3 = 11.2, 2.3, 1.4
def  fun5(a1, a2):
    return a1/ a2

def  fun6(s1,s2,s3):
    return fun5(s1,s2)/s3

print(fun5(v1,v2))

print(fun6(v1, v2, v3))

