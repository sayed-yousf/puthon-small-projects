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
g_pass = []
for new in range(0,nr_letter):
    g_pass.append(random.choice(letters))

for new in range(0,nr_number):
    g_pass.append(random.choice(number))

for new in range(0,nr_symbol):
    g_pass.append(random.choice(symbols))

print(g_pass)
random.shuffle(g_pass)
g2 =""
for w in g_pass:
    g2 += w

print(g2)