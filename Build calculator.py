def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def calculator():
    print("Welcome to the Python Calculator!")
    
    while True:
        try:
            num1 = float(input("Enter the first number: "))
            op = input("Enter operation (+, -, *, /): ")
            num2 = float(input("Enter the second number: "))

            if op == '+':
                result = add(num1, num2)
            elif op == '-':
                result = subtract(num1, num2)
            elif op == '*':
                result = multiply(num1, num2)
            elif op == '/':
                if num2 == 0:
                    raise ZeroDivisionError("Cannot divide by zero.")
                result = divide(num1, num2)
            else:
                print("Invalid operator! Please use +, -, *, or /.")
                continue

            print(f"\nResult: {num1} {op} {num2} = {result}\n")

        except ValueError:
            print("Invalid input! Please enter numeric values.\n")
        except ZeroDivisionError as e:
            print(f"Error: {e}\n")
        except Exception as e:
            print(f"An unexpected error occurred: {e}\n")

        again = input("Do you want to perform another calculation? (yes/no): ").lower()
        if again != 'yes':
            print("Thank you for using the calculator!")
            break

# Run the calculator
calculator()