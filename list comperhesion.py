
listcom = [fri for fri in range(8, -1, -2)]
print(listcom)

seclist = [sec**sec for sec in range(1, 6)]
print(seclist)

trilist = [tri for tri in range(2, 10) if tri != 5 and tri != 6 and tri != 2 and tri != 3]
print(trilist)

frilist = [fri for fri in range(1, 10) if fri != 3]
print(frilist)

print("the new lasssen the list slicing")
sliclist = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
print(sliclist)
print(sliclist[5])
sli1 = sliclist[::4]
print(sli1)
sli1 = sliclist[14:1:-3]
print(sli1)
sli1 = sliclist[::-1]
print(sli1)

print(",,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,")
# 2.c.
range1 = range(5, 21, 5)
# 3.a.
def aalla (a_range):
    for element in range(0, len(a_range)):
        print(a_range[element])
# 3.b
print(aalla(range1))



