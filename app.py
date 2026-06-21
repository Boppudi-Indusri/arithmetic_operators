# Simple Calculator Program
# This program takes two numbers as input from the user
# and performs addition, subtraction, multiplication, and division.

# Get input from the user
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

# Perform arithmetic operations
addition_result = first_number + second_number
subtraction_result = first_number - second_number
multiplication_result = first_number * second_number

# Display the results
print("\nResults:")
print("Addition:", addition_result)
print("Subtraction:", subtraction_result)
print("Multiplication:", multiplication_result)

# Check for division by zero before performing division
if second_number != 0:
    division_result = first_number / second_number
    print("Division:", division_result)
else:
    print("Division: Error! Division by zero is not allowed.")