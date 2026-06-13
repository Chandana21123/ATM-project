pin = 1234
balance = 1000

userpin = int(input("Enter your ATM PIN: "))

print("================ Welcome to ATM ================")

if userpin == pin:
    while True:
        print("\n1. Deposit your amount")
        print("2. Check your balance")
        print("3. Withdraw your amount")
        print("4. Exit")

        choice = int(input("Select 1-4 options: "))

        if choice == 1:
            deposit = float(input("Enter your deposit amount: "))
            balance = balance + deposit
            print("Amount deposited successfully.")

        elif choice == 2:
            print("Your current balance is:", balance)

        elif choice == 3:
            withdraw = float(input("Enter your withdraw amount: "))

            print("Your withdraw amount is:", withdraw)

            if withdraw <= balance:
                balance = balance - withdraw
                print("Please collect your cash")
                print("Thanks for visiting")
            else:
                print("Insufficient balance")

        elif choice == 4:
            print("Thanks for visiting ATM")
            break

        else:
            print("Invalid option")

else:
    print("Enter correct PIN")
