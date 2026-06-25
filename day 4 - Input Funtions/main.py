name = input("enter the name")
print("hello",name) 

age = int(input("enter your age"))
print ("your age is",age)

cgpa = float(input("enter your cgpa"))
print("your cgpa is", cgpa)

first_name, last_name = input("enter first and last name").split()
print("your first name is",first_name)
print("your last name is", last_name)

a, b, c = map(int, input("Enter three numbers: ").split())
print("sum =", a+b+c )

numbers = list(map(int,input("enter the numbers").split()))
print("list = ", numbers)

data = tuple(map(int,input("enter the numbers").split()))
print("tuple = ", data) 

ch = input("enter an character:")[0]
print ("character ",ch)