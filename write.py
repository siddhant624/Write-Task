
import random

balance = 0.0
total_deposits = 0.0
total_withdrawals = 0.0
total_transactions = 0

transactions = []
transaction_ids = set()


def generate_transaction_id():
    while True:
        txn_id = "TXN" + str(random.randint(10000000, 99999999))
        if txn_id not in transaction_ids:
            transaction_ids.add(txn_id)
            return txn_id


def get_amount():
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Error: Amount must be greater than zero.")
            return None
        return amount
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return None


def transaction_report(txn_id, txn_type, amount):
    print("\n----- TRANSACTION REPORT -----")
    print("Transaction ID :", txn_id)
    print("Transaction Type:", txn_type)
    print("Transaction Amount: Rs.", format(amount, ".2f"))
    print("Updated Balance: Rs.", format(balance, ".2f"))
    print("-----------------------------")


def deposit():
    global balance, total_deposits, total_transactions

    amount = get_amount()

    if amount is not None:
        balance += amount
        total_deposits += amount
        total_transactions += 1

        txn_id = generate_transaction_id()

        transactions.append((txn_id, "Deposit", amount))

        transaction_report(txn_id, "Deposit", amount)


def withdraw():
    global balance, total_withdrawals, total_transactions

    amount = get_amount()

    if amount is not None:
        if amount > balance:
            print("Insufficient balance!")
            return

        balance -= amount
        total_withdrawals += amount
        total_transactions += 1

        txn_id = generate_transaction_id()

        transactions.append((txn_id, "Withdrawal", amount))

        transaction_report(txn_id, "Withdrawal", amount)


def check_balance():
    print("\nCurrent Account Balance: Rs.",
          format(balance, ".2f"))


def final_summary():
    print("\n========== FINAL TRANSACTION SUMMARY ==========")
    print("Total Transactions :", total_transactions)
    print("Total Deposits     : Rs.", format(total_deposits, ".2f"))
    print("Total Withdrawals  : Rs.", format(total_withdrawals, ".2f"))
    print("Final Balance      : Rs.", format(balance, ".2f"))
    print("================================================")

    if transactions:
        print("\nTransaction History:")
        for txn in transactions:
            print(txn[0], "|", txn[1], "| Rs.", format(txn[2], ".2f"))


# Main Program

while True:
    try:
        balance = float(input("Enter initial account balance: "))
        if balance < 0:
            print("Initial balance cannot be negative.")
            continue
        break
    except ValueError:
        print("Please enter a valid number.")

while True:
    print("\n========== BANKING SYSTEM ==========")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Quit")

    choice = input("Enter your choice: ")

    if choice == '1':
        deposit()

    elif choice == '2':
        withdraw()

    elif choice == '3':
        check_balance()

    elif choice == '4':
        final_summary()
        print("Thank you for using our banking system!")
        break

    else:
        print("Invalid menu choice. Please try again.")
