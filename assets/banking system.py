menu = '''
----------------------
Banking System 1.0
----------------------
1. Check Available Balance
2. Withdraw Cash
3. Deposit Cash
4. Transfer Money
0. Exit
----------------------
'''

amount = 0.0

while True:
    print(menu)

    # Prevents crashing if menu option is not a number
    try:
        option = int(input('Select Option from Menu: '))
    except ValueError:
        print("Invalid menu option. Please enter numbers only.")
        continue

    if option == 0:
        print("Terminating Program......")
        break

    elif option == 1:
        print(f"Your current balance is: {amount}")

    elif option == 2:

        # Prevents crashing if withdrawal amount is not a number
        try:
            withdraw = float(input('Enter amount to withdraw: '))
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue

        if withdraw <= amount:
            print(f"Initial Balance was: {amount}")
            amount -= withdraw
            print(f"Final Balance after withdrawing {withdraw} is: {amount}")
        else:
            print(f"Insufficient funds. Your current balance is only: {amount}")

    elif option == 3:

        # Prevents crashing if deposit amount is not a number
        try:
            cash = float(input('Deposit amount: '))
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue

        print(f"Initial Balance was: {amount}")
        amount += cash
        print(f"Final Balance after depositing {cash} is: {amount}")

    elif option == 4:
        recipient = input('Enter recipient name: ')

        # Prevents crashing if transfer amount is not a number
        try:
            transfer = float(input('Enter amount to transfer: '))
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue

        if transfer <= amount:
            print(f"Initial Balance was: {amount}")
            amount -= transfer
            print(f"Transfer of {transfer} to {recipient} successful.")
            print(f"Final Balance is: {amount}")
        else:
            print(f"Insufficient funds. Cannot transfer {transfer}. Current balance: {amount}")

    else:
        print("Option not available")

print("Have a nice day!")