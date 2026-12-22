print("===== SIMPLE CALCULATOR =====")

try:
    num1 = float(input("Enter First Number: "))
    num2 = float(input("Enter Second Number: "))

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        print("Result:", num1 + num2)

    elif choice == 2:
        print("Result:", num1 - num2)

    elif choice == 3:
        print("Result:", num1 * num2)

    elif choice == 4:
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero!")

    else:
        print("Invalid Choice!")

except ValueError:
    print("Please Enter Valid Numbers!")