# check if number is positive,negative or zero
num = int(input("Enter a number: "))
if(num>0):
    print("number is positive")
elif(num==0):
    print("number is zero")
else:
    print("number is negative")

# check if a number is even or odd
num = int(input("enter a number: "))
if(num %2==0):
    print("number is even")
else:
    print("number is odd")

# Check whether a student passed or failed
marks = int(input("enter the marks: "))
if(marks>=40):
    print("student passed")
else:
    print("student failed")

    # check for voting eligibility
age = int(input("enter your age: "))
if(age >=18):
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")

# check to find greater of two numbers
n1 = int(input("enter first number: "))
n2 = int(input("enter the second number: "))
if(n1>n2):
    print(n1,"is greater")
elif(n1==n2):
    print("both numbers are equal")
else:
    print(n2,"is greater")
    print("thank you for using this program")