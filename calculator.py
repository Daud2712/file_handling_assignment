# calculator.py

# --- Step 1: Get user input ---

# Ask the user to enter the first number and store it as a string.
num1_str = input("Enter the first number: ")

# Ask the user for the mathematical operation.
operator = input("Enter an operator (+, -, *, /): ")

# Ask the user to enter the second number.
num2_str = input("Enter the second number: ")


# --- Step 2: Convert input and perform calculation ---

# Use a try-except block to handle potential errors if the user enters non-numeric text.
try:
    # Convert the number strings to floating-point numbers to allow decimals.
    num1 = float(num1_str)
    num2 = float(num2_str)

    # Use an if-elif-else structure to check which operator was entered.
    if operator == '+':
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")

    elif operator == '-':
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")

    elif operator == '*':
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")

    elif operator == '/':
        # Special check: Make sure we are not dividing by zero.
        if num2 == 0:
            print("Error: Cannot divide by zero.")
        else:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")

    else:
        # If the operator is not one of the valid options, show an error.
        print("Invalid operator. Please use one of the following: +, -, *, /")

except ValueError:
    # This message is shown if the user's input for numbers could not be converted to a float.
    print("Invalid input. Please make sure you enter valid numbers.")