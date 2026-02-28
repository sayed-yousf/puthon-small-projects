#bmi culculter
hieght = float(input("enter a odd or hieght number in meter"))
weight = float(input("enter a odd or weight number"))
bmi = weight / (hieght ** 2)
print(bmi)

if bmi<18.5:
  print(f'your BMI number is "{bmi}"and you are underweihgt')
elif 18.5<bmi<25:
  print(f'your BMI number is "{bmi}"and you have a normalweihgt')
elif 25<bmi<30:
  print(f'your BMI number is "{bmi}"and you are overweihgt')
elif 30<bmi<35:
  print("obese")
else:
  print('extrem obese')