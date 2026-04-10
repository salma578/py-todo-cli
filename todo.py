# Simple Calculator Program

# addition function
def add(a, b):
    return a + b

# subtraction function
def subtract(a, b):
    return a - b

# multiplication function
def multiply(a, b):
    return a * b

# division function
def divide(a, b):
    if b == 0:
        print("Cannot divide by zero")
        return None
    return a / b


print("Welcome to Simple Calculator")

while True:
    print("\nChoose an operation")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("5 - Exit")

    choice = input("Enter your choice: ")

    if choice == "5":
        print("Thank you for using calculator")
        break

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
        print("Result:", add(num1, num2))

    elif choice == "2":
        print("Result:", subtract(num1, num2))

    elif choice == "3":
        print("Result:", multiply(num1, num2))

    elif choice == "4":
        result = divide(num1, num2)
        if result is not None:
            print("Result:", result)

    else:
        print("Invalid option. Try again.")