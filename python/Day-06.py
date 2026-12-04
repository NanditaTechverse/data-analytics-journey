# Create a function square() that accepts a number and returns its square.
def square(n):
    return n * n

n = int(input("Enter a number: "))
result = square(n)
print("Square of", n, "is", result)

# Create a function check_number() that accepts a number and returns whether it is even or odd
def check_number(n):
    if n%2==0:
        return n, "is an even number."
    else:
        return n, "is an odd number."

n = int(input("Enter a number: "))
check_number(n)
print(check_number(n))

# Create a function that accepts three numbers and returns the largest.
def largest(num1, num2, num3):
    if (num1 >= num2) and (num1 >= num3):
        largest = num1
    elif (num2 >= num1) and (num2 >= num3):
        largest = num2
    else:
        largest = num3

    return largest

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

result = largest(num1, num2, num3)
print("The largest number is", result)

# Factorial Calculator using a Function and For Loop
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result = result * i

    return result


num = int(input("Enter number: "))

if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial:", factorial(num))

# Write a function that accepts a list of numbers and returns the second-largest unique element
def second_largest_unique(numbers):
    unique_numbers = list(set(numbers))
    unique_numbers.sort(reverse=True)
    if len(unique_numbers) < 2:
        return None
    return unique_numbers[1]

# Example usage:
numbers = [4, 1, 7, 3, 9, 2, 8, 5]
result = second_largest_unique(numbers)
print("The second-largest unique element is:", result)
