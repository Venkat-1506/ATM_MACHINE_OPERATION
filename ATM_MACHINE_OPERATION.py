pin = int(input("Create your ATM PIN: "))
balance = 5000
print("PIN created successfully!")

while True:
    entered_pin = int(input("\nEnter your PIN to continue: "))

    if entered_pin == pin:
        print("\n--- ATM Menu ---")
        print("1. Balance Enquiry")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Your current balance is Rs.", balance)

        elif choice == 2:
            deposit = int(input("Enter amount to deposit: "))
            balance += deposit
            print("Deposit successful")

        elif choice == 3:
            withdraw = int(input("Enter amount to withdraw: "))
            if withdraw <= balance:
                balance -= withdraw
                print("Withdrawal successful")
            else:
                print("Not enough balance")

        elif choice == 4:
            print("Thank you for using the ATM")
            break

        else:
            print("Invalid option")

    else:
        print("Wrong PIN. Try again.")
