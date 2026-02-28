import random
letters =['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
          'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
          'v', 'w', 'x', 'y', 'z',
          'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K',
          'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W',
          'X', 'Y', 'Z']
number = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','@','#','$','%','^','&','*','(',')','+']
print('welcome to the pypassword generator')
nr_letter =int(input("how many letters would you like in your password? \n"))
nr_number =int(input("how many number would you like in your password? \n"))
nr_symbol =int(input("how many symbol would you like in your password? \n"))
g_pass = ""
for new in range(0,nr_letter):
    r_num = str(random.choice(letters))
    g_pass += r_num

for new in range(0,nr_number):
    r_num = str(random.choice(number))
    g_pass += r_num

for new in range(0,nr_symbol):
    r_num = str(random.choice(symbols))
    g_pass += r_num

print(g_pass)
g2 =""
for w in range(0,len(g_pass)):
    r = random.randint(1,len(g_pass)-1)
    g2 += g_pass[r]

print(g2)