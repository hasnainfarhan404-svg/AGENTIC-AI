def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero is not allowed."
    return x / y

# Yeh function check karega agar number ke end mein .0 hai, to use simple integer bana dega
def format_number(val):
    if isinstance(val, (int, float)):
        # Agar number rounded hai (jaise 7.0), to float se int mein convert kar do
        return int(val) if val.is_integer() else val
    return val

def calculator():
    print("--- Simple Python Calculator ---")
    print("Select an operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Exit")

    while True:
        choice = input("\nEnter choice (1, 2, 3, 4, 5): ")

        if choice == '5':
            print("Goodbye!")
            break

        if choice in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter numbers only.")
                continue

            # Numbers ko clean format mein convert karna print se pehle
            n1 = format_number(num1)
            n2 = format_number(num2)

            if choice == '1':
                ans = format_number(add(num1, num2))
                print(f"Result: {n1} + {n2} = {ans}")
            elif choice == '2':
                ans = format_number(subtract(num1, num2))
                print(f"Result: {n1} - {n2} = {ans}")
            elif choice == '3':
                ans = format_number(multiply(num1, num2))
                print(f"Result: {n1} * {n2} = {ans}")
            elif choice == '4':
                ans = format_number(divide(num1, num2))
                print(f"Result: {n1} / {n2} = {ans}")
        else:
            print("Invalid Input. Please choose a valid option (1-5).")

if __name__ == "__main__":
    calculator()