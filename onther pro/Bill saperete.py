name_spt = input("give all of your name and sapereted with camma")
name = name_spt.split(",")
print(name)
num2 =len(name)
print(num2)
import random
num = random.randint(0,num2-1)
print(name[num])

#a good way to do this  task from line 4
#import random
#the_preson_will_pay = random.choice(name)
#print(the_preson_will_pay)