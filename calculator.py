# Program 2: Basic Calculator (All Operators + Division-by-Zero Error)

def calculate():
    num1 = float(input("Enter the first number: "))
    operator = input("Enter an operator (+, -, *, /): ").strip()
    num2 = float(input("Enter the second number: "))

    if operator == "+":
        print(f"Result: {num1} + {num2} = {num1 + num2}")
    elif operator == "-":
        print(f"Result: {num1} - {num2} = {num1 - num2}")
    elif operator == "*":
        print(f"Result: {num1} * {num2} = {num1 * num2}")
    elif operator == "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            print(f"Result: {num1} / {num2} = {num1 / num2}")
    else:
        print("Error: Invalid operator. Please choose +, -, *, or /.")

if __name__ == "__main__":
    calculate()
