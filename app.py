def calculator():
    print("Simple Calculator using Python and Docker")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    op = input("Enter operation (+, -, *, /): ")

    if op == '+':
        print(f"Result: {a + b}")
    elif op == '-':
        print(f"Result: {a - b}")
    elif op == '*':
        print(f"Result: {a * b}")
    elif op == '/':
        if b != 0:
            print(f"Result: {a / b}")
        else:
            print("Error: Division by zero is not allowed.")
    else:
        print("Invalid operator")

if __name__ == "__main__":
    calculator()
