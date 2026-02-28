#def greed(name, location):
 #   print(f"hi{name} ")
  #  print("how ")
   # print(f" are you{location}")

#\greed("yuosf","5th tamani")
import math
test_h = int(input("h of the wall :"))
test_w = int(input("w of the wall :"))
coverage = 5

def point_calc(h,w,cover):
    x = (h*w)/cover
    y = math.ceil(x)
    print(f"you need {y} cans for paint")


point_calc(h=test_h,w=test_w,cover=coverage)