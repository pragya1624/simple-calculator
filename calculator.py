import math

def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b

def divide(a, b):
    if b == 0: return "Error! Cannot divide by zero."
    return a / b

def power(a, b): return a ** b

def square_root(a):
    if a < 0: return "Error! Cannot find square root of negative number."
    return math.sqrt(a)

def percentage(a, b): return (a / 100) * b
def modulus(a, b): return a % b

def calculator():
    print("=" * 40)
    print("       Calculator 🧮")
    print("=" * 40)

    while True:
        print("\nOperations:")
        print("1. Addition          (+)")
        print("2. Subtraction       (-)")
        print("3. Multiplication    (*)")
        print("4. Division          (/)")
        print("5. Power             (^)")
        print("6. Square Root       (√)")
        print("7. Percentage        (%)")
        print("8. Modulus/Remainder (mod)")
        print("0. Exit")

        choice = input("\nChoose operation (0-8): ")

        if choice == "0":
            print("\nThank you for using Calculator. Goodbye! 👋")
            break

        elif choice in ["1","2","3","4","5","7","8"]:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input! Please enter numbers only.")
                continue

            if choice == "1":
                print(f"Result: {num1} + {num2} = {add(num1, num2)}")
            elif choice == "2":
                print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == "3":
                print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
            elif choice == "4":
                print(f"Result: {num1} / {num2} = {divide(num1, num2)}")
            elif choice == "5":
                print(f"Result: {num1} ^ {num2} = {power(num1, num2)}")
            elif choice == "7":
                print(f"Result: {num1}% of {num2} = {percentage(num1, num2)}")
            elif choice == "8":
                print(f"Result: {num1} mod {num2} = {modulus(num1, num2)}")

        elif choice == "6":
            try:
                num1 = float(input("Enter number: "))
            except ValueError:
                print("Invalid input! Please enter numbers only.")
                continue
            print(f"Result: √{num1} = {square_root(num1)}")

        else:
            print("Invalid choice! Please choose between 0-8.")

calculator()
