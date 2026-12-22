balance = 5000

while True:

    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    try:
        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            print("Your Balance:", balance)

        elif choice == 2:
            amount = float(input("Enter Deposit Amount: "))

            if amount > 0:
                balance += amount
                print("Deposit Successful!")
            else:
                print("Enter a Positive Amount!")

        elif choice == 3:
            amount = float(input("Enter Withdrawal Amount: "))

            if amount <= 0:
                print("Enter a Positive Amount!")

            elif amount <= balance:
                balance -= amount
                print("Withdrawal Successful!")

            else:
                print("Insufficient Balance!")

        elif choice == 4:
            print("Thank You for Using ATM!")
            break

        else:
            print("Invalid Choice!")

    except ValueError:
        print("Please Enter Valid Input!")