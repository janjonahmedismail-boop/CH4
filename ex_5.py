#Display a menu (1. Add, 2. Subtract, 3. Multiply, 4. Divide, 5. Quit). Implement each math operation as its own separate function!
def add(a, b):
    return a + b
 
def subtract(a, b):
    return a - b
 
def multiply(a, b):
    return a * b
 
def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b
 
 
# Main program
while True:
    print("\n1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Quit")
 
    choice = input("Enter your choice (1-5): ")
 
    if choice == "5":
        print("Goodbye!")
        break
 
    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice!")
        continue
 
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid number!")
        continue
 
    if choice == "1":
        print("Result:", add(num1, num2))
 
    elif choice == "2":
        print("Result:", subtract(num1, num2))
 
    elif choice == "3":
        print("Result:", multiply(num1, num2))
 
    elif choice == "4":
        print("Result:", divide(num1, num2))
