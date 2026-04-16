import sys
import io
from art import logo

# Force stdout to use UTF-8 encoding (fixes Unicode errors in Windows console)
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def calculator():
    print(logo)
    print("Welcome to the Python Calculator!")
    
    # Simple calculator loop
    while True:
        num1 = float(input("Enter first number: "))
        op = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                print("Error: Division by zero!")
                continue
        else:
            print("Invalid operator!")
            continue

        print(f"Result: {result}")

        # Ask if user wants another calculation
        again = input("Do you want to calculate again? (y/n): ").lower()
        if again != "y":
            print("Goodbye!")
            break

# Run the calculator
calculator()