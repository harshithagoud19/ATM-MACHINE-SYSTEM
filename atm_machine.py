# atm_machine.py
import sys
from datetime import datetime

# ---------- Predefined Accounts ----------
# Each account is a dictionary with: name, pin, balance, and transactions list
accounts = [
    {"name": "A","pin": "1111", "balance": 5000.0, "transactions": []},
    {"name": "B","pin": "2222", "balance": 3000.0, "transactions": []},
    {"name": "C","pin": "3333", "balance": 7000.0, "transactions": []},
    {"name": "D","pin": "4444", "balance": 1000.0, "transactions": []},
    {"name": "E","pin": "5555", "balance": 4500.0, "transactions": []},
    {"name": "F","pin": "6666", "balance": 3500.0, "transactions": []},
    {"name": "G","pin": "7777", "balance": 2000.0, "transactions": []},
    {"name": "H","pin": "8888", "balance": 6000.0, "transactions": []},
    {"name": "I","pin": "9999", "balance": 8000.0, "transactions": []},
    {"name": "J","pin": "0000", "balance": 2500.0, "transactions": []},
]

# ---------- Helper Functions ----------
def find_account(name, pin):
    for acc in accounts:
        if acc["name"].lower() == name.lower() and acc["pin"] == pin:
            return acc
    return None

def record_transaction(account, action, amount=0.0):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    account["transactions"].append(f"{timestamp} - {action} {amount if amount else ''}")

def check_balance(account):
    print(f"\nCurrent Balance: ₹{account['balance']:.2f}")
    record_transaction(account, "Checked balance")

def deposit(account):
    try:
        amount = float(input("Enter amount to deposit: ₹"))
        if amount <= 0:
            print("Amount must be positive.")
            return
        account["balance"] += amount
        print(f"₹{amount:.2f} deposited successfully.")
        record_transaction(account, "Deposited", amount)
    except ValueError:
        print("Invalid amount.")

def withdraw(account):
    try:
        amount = float(input("Enter amount to withdraw: ₹"))
        if amount <= 0:
            print("Amount must be positive.")
            return
        if amount > account["balance"]:
            print("Insufficient funds.")
            return
        account["balance"] -= amount
        print(f"₹{amount:.2f} withdrawn successfully.")
        record_transaction(account, "Withdrew", amount)
    except ValueError:
        print("Invalid amount.")

def transaction_history(account):
    print("\n--- Transaction History ---")
    if not account["transactions"]:
        print("No transactions yet.")
    else:
        for t in account["transactions"]:
            print(t)

def atm_menu(account):
    while True:
        print("\n----- ATM Menu -----")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. View Transaction History")
        print("5. Exit")
        choice = input("Choose an option: ")
        
        if choice == "1":
            check_balance(account)
        elif choice == "2":
            deposit(account)
        elif choice == "3":
            withdraw(account)
        elif choice == "4":
            transaction_history(account)
        elif choice == "5":
            print("Thank you for using the ATM. Goodbye!\n")
            break
        else:
            print("Invalid option. Try again.")

# ---------- Main Program ----------
def main():
    print("==== Welcome to the Python ATM ====")
    name = input("Enter your name: ").strip()
    pin = input("Enter your 4-digit PIN: ").strip()

    account = find_account(name, pin)
    if account:
        print(f"\nHello {account['name']}!")
        atm_menu(account)
    else:
        print("Invalid name or PIN. Access Denied.")
        sys.exit()

if __name__ == "__main__":
    main()
