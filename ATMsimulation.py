print("-----Welcome to ATM-----")
balance=10000000
while True:
    print("1.Check Balance")
    print("2.Deposit Amount")
    print("3.Withdraw Amount")
    print("4.Exit")

    choice=input("Enter your choice:")

    if choice == "1":
        print ( "\n Your current balance is:", balance)

    elif choice == "2":
        amount=float(input("Enter deposit amount:"))

        if amount>0:
            print("Amount deposited successfully")

            balance=balance+amount
            print("Updated balance:",balance)
        else:
            print("Please enter valid amount")

    elif choice == "3":
        amount=float(input("Enter withdrawal amount"))

        if amount<=0:
            print("Please enter valid amount")

        elif amount > balance:
            print("Insufficient balance")

        else:
            print("Please collect your cash")

            balance=balance-amount
            print("Remaining balance:", balance)

    elif choice == "4":
        print("\nThank you for using this system.")
        break

    else:
        print("Invalid Choice , Please select(1-4):")
