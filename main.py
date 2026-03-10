from calculator import add, subtract, multiply, divide


def get_number(prompt):
    """Get a valid number from user input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_operation():
    """Get a valid operation choice from user."""
    operations = {
        '1': (add, '+'),
        '2': (subtract, '-'),
        '3': (multiply, '*'),
        '4': (divide, '/')
    }
    
    while True:
        print("\nSelect operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        
        choice = input("Enter choice (1/2/3/4): ").strip()
        
        if choice in operations:
            return operations[choice]
        print("Invalid choice. Please select 1, 2, 3, or 4.")


def main():
    """Main function to run the interactive calculator."""
    print("=" * 40)
    print("Welcome to the Python Calculator!")
    print("=" * 40)
    
    while True:
        try:
            # Get input from user
            num1 = get_number("\nEnter first number: ")
            num2 = get_number("Enter second number: ")
            
            # Get operation
            operation_func, operation_symbol = get_operation()
            
            # Perform calculation
            result = operation_func(num1, num2)
            
            # Display result
            print(f"\n{num1} {operation_symbol} {num2} = {result}")
            
        except ValueError as e:
            print(f"Error: {e}")
        
        # Ask if user wants to continue
        again = input("\nPerform another calculation? (yes/no): ").strip().lower()
        if again not in ['yes', 'y']:
            print("\nThank you for using the calculator. Goodbye!")
            break


if __name__ == "__main__":
    main()
