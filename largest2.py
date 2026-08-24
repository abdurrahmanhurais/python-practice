n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))
n3 = int(input("Enter second number: "))

if n1 >= n2 and n1 >= n3:
    print("largest number =",n1)
elif n2 >= n1 and n2 >= n3:
    print("largest number =",n2)
else:
    print(" largest number =",n3)