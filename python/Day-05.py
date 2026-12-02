# Print the multiplication table of a number using a for loop
n = int(input("Enter the number: "))
i = 1
for i in range(1, 11):
    print(n,"*",i,"=",n*i)

# Calculate the sum of numbers from 1 to 100 using a while loop
sum  = 0
for i in range(1, 101):
    sum = sum + i
print("The sum of first 100 natural numbers is:", sum)

# Print numbers from 1 to 20, skipping 10 using continue
i = 1
for i in range(1, 21):
    if(i==10):
        continue
    print(i)
    

# secret number that user guesses
    sec_num = 13
    while True:
        guess = int(input("Guess the number: "))
        if guess < sec_num:
            print("Too low! Try again.")
        elif guess > sec_num:
            print("Too high! Try again.")
        else:
            print("Congratulations! You guessed the number.")
            break
    