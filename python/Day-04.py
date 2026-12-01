# Take a number from 1 to 7 and display the corresponding day of the week using match-case
day = int(input("Enter a number from 1 to 7: "))
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")  
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")   
    case 7:
        print("Sunday")
    case _:
        print("Invalid input. Please enter a number from 1 to 7.")

# Create a simple transport selector: 1 = Bus, 2 = Train, 3 = Flight, 4 = Taxi. Display the selected transport and its basic fare
transport = int(input("Select a transport option (1 = Bus, 2 = Train, 3 = Flight, 4 = Taxi): "))
match transport:
    case 1:
        print("You selected Bus. Basic fare: $2")
    case 2:
        print("You selected Train. Basic fare: $5")
    case 3:
        print("You selected Flight. Basic fare: $100")
    case 4:
        print("You selected Taxi. Basic fare: $10")
    case _:
        print("Invalid selection. Please choose a valid transport option.")

# Create a calculator using match-case for +, -, *, and /. Handle division by zero
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operation = input("Enter the operation (+, -, *, /): ")
match operation:
    case "+":
        result = num1 + num2
        print(f"The result of {num1} + {num2} is: {result}")
    case "-":
        result = num1 - num2
        print(f"The result of {num1} - {num2} is: {result}")
    case "*":
        result = num1 * num2
        print(f"The result of {num1} * {num2} is: {result}")
    case "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            result = num1 / num2
            print(f"The result of {num1} / {num2} is: {result}")
    case _:
        print("Invalid operation. Please enter one of the following: +, -, *, /.")
       