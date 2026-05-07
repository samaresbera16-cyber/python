##ATM Menu Program (Python)

balance = 100000

while True:
    print("\n----ATM MENU----")
    print("1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Your balance is:", balance)

    elif choice == 2:
        deposit = int(input("Enter your deposit amount: "))
        if deposit > 0:
            balance = balance + deposit
            print("Your amount successfully deposited.")
            print("New balance:", balance)
        else:
            print("Invalid Amount!!")

    elif choice == 3:
        withdraw = int(input("Enter your withdraw amount: "))
        if withdraw <= 0:
            print("Invalid Amount!!")
        elif withdraw > balance:
            print("Insufficient Balance!!")
        else:
            balance = balance - withdraw
            print("Withdraw Successful.")
            print("New balance:", balance)

    elif choice == 4:
        print("Thank you for exiting")
        break

    else:
        print("Invalid choice!! Please try again.")
