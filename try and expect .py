import sys
fri = input("inter a integer ")
sec = input("inter a integer ")
fri1 = 0.21
sec1 = .21
print("your changes is $" + "%.2f" % (fri1 - sec1) + "have a nice day")

"""
print("hi yousf %s how is your %s day"%(fri/sec))

"""
#print("hi yousf  how is your day"+"%.2f" % (fri + sec))


def xpp(n,s):
    try:
        try:
            print(int(fri)/int(sec))
        except ZeroDivisionError:
            print("do not enter 0")
    except:
        print("plase do not enter things but integer")

xpp(fri,sec)