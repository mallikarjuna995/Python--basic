number1=int(input("enter a value:"))
number2=int(input("enter a value:"))
operater=input("enter a operater:")
if operater=="+":
  print(f"addition of 2 numbers:{number1+number2}")
elif operater=="-":
  print(f"substraction of 2 numbers:{number1-number2}")
elif operater=="*":
  print(f"multiplication of 2 numbers:{number1*number2}")
elif operater=="/":
  print(f"division of 2 numbers:{number1/number2}")
else:
  print("zero")
