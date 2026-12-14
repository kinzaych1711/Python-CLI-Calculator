

import math

print("===== PYTHON CLI CALCULATOR =====")

while True:

    print("\nSelect an Operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Floor Division (//)")
    print("6. Remainder (%)")
    print("7. Exponentiation (**)")
    print("8. Square Root (√)")
    print("9. Exit")

    choice = input("\nEnter your choice (1-9): ").strip()

    if choice == "9":
        print("Calculator closed. Goodbye!")
        break

    if choice not in ["1", "2", "3", "4", "5", "6", "7", "8"]:
        print("Error: Invalid menu choice!")
        continue

    try:
        num1 = float(input("Enter first number: "))

        if not math.isfinite(num1):
            print("Error: Please enter a valid number.")
            continue

        # Square Root Operation
        if choice == "8":

            if num1 >= 0:
                result = math.sqrt(num1)
                print("Square Root:", result)
            else:
                print("Error: Cannot calculate square root of a negative number.")

            continue

        num2 = float(input("Enter second number: "))

        if not math.isfinite(num2):
            print("Error: Please enter a valid number.")
            continue

    except ValueError:
        print("Error: Please enter numeric values only!")
        continue

    # Division by zero validation
    if (choice == "4" or choice == "5" or choice == "6") and num2 == 0:
        print("Error: Cannot divide by zero!")
        continue

    if choice == "1":
        result = num1 + num2

    elif choice == "2":
        result = num1 - num2

    elif choice == "3":
        result = num1 * num2

    elif choice == "4":
        result = num1 / num2

    elif choice == "5":
        result = num1 // num2

    elif choice == "6":
        result = num1 % num2

    elif choice == "7":
        result = num1 ** num2

    print("Result:", result)

