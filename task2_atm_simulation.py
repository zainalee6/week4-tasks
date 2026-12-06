# Task 2: ATM Withdrawal Simulation
balance = 50000

while True:
    print("\n1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        print(f"Current balance: Rs. {balance}")
    elif choice in ("2", "3"):
        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("Invalid amount.")
            continue
        if amount <= 0:
            print("Amount must be greater than zero.")
        elif choice == "2":
            balance += amount
            print(f"Deposited Rs. {amount}. New balance: Rs. {balance}")
        elif amount > balance:
            print("Insufficient balance. Withdrawal rejected.")
        else:
            balance -= amount
            print(f"Withdrew Rs. {amount}. New balance: Rs. {balance}")
    elif choice == "4":
        print("Thank you for using the ATM. Goodbye!")
        break
    else:
        print("Invalid option. Please choose 1-4.")
