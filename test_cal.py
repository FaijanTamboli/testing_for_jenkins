# Simple Python Calculator

def show_menu():
    """Displays the calculator menu."""
    print("--- Simple Calculator ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")
    print("-----------------------")

def calculate():
    """Gets user input, performs the chosen calculation, and prints the result."""
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Error: Invalid input. Please enter valid numbers.")
        print("") # Add a blank line for readability
        return

    operation = choice
    result = 0

    if operation == '1':
        result = num1 + num2
        op_symbol = '+'
    elif operation == '2':
        result = num1 - num2
        op_symbol = '-'
    elif operation == '3':
        result = num1 * num2
        op_symbol = '*'
    elif operation == '4':
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            print("") # Add a blank line
            return
        result = num1 / num2
        op_symbol = '/'
    
    print("=======================")
    print(f"Result: {num1} {op_symbol} {num2} = {result}")
    print("=======================")
    print("") # Add a blank line for readability

# Main loop for the calculator
if __name__ == "__main__":
    while True:
        show_menu()
        choice = input("Choose an operation (1-5): ")

        if choice in ('1', '2', '3', '4'):
            calculate()
        elif choice == '5':
            print("Exiting calculator. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 5.")
            print("") # Add a blank line
