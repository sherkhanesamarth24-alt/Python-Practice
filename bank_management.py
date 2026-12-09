

import json
import os

class BankAccount:

    FILE = "accounts.json"

    def __init__(self):
        self.accounts = self.load_accounts()

    def load_accounts(self):
        if os.path.exists(self.FILE):
            try:
                with open(self.FILE, "r") as file:
                    return json.load(file)
            except (json.JSONDecodeError, OSError):
                return {}
        return {}

    def save_accounts(self):
        with open(self.FILE, "w") as file:
            json.dump(self.accounts, file, indent=4)

    def create_account(self, name, account_no, balance):
        if account_no in self.accounts:
            print("Account already exists!")
            return

        if balance < 0:
            print("Invalid opening balance!")
            return

        self.accounts[account_no] = {
            "name": name,
            "balance": balance,
            "transactions": []
        }

        self.save_accounts()
        print("Account created successfully!")

    def deposit(self, account_no, amount):
        account = self.accounts.get(account_no)

        if account and amount > 0:
            account["balance"] += amount
            account["transactions"].append(f"Deposited: {amount}")
            self.save_accounts()
            print("Deposit successful!")
        else:
            print("Invalid account or amount!")

    def withdraw(self, account_no, amount):
        account = self.accounts.get(account_no)

        if account and 0 < amount <= account["balance"]:
            account["balance"] -= amount
            account["transactions"].append(f"Withdrawn: {amount}")
            self.save_accounts()
            print("Withdrawal successful!")
        else:
            print("Invalid amount or insufficient balance!")

    def check_balance(self, account_no):
        account = self.accounts.get(account_no)

        if account:
            print("Account Holder:", account["name"])
            print("Balance:", account["balance"])
        else:
            print("Account not found!")

    def show_transactions(self, account_no):
        account = self.accounts.get(account_no)

        if account:
            print("\nTransaction History:")
            for transaction in account["transactions"]:
                print(transaction)
        else:
            print("Account not found!")


bank = BankAccount()

while True:
    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            name = input("Enter name: ")
            account_no = input("Enter account number: ")
            balance = float(input("Opening balance: "))
            bank.create_account(name, account_no, balance)

        elif choice == "2":
            account_no = input("Account number: ")
            amount = float(input("Deposit amount: "))
            bank.deposit(account_no, amount)

        elif choice == "3":
            account_no = input("Account number: ")
            amount = float(input("Withdrawal amount: "))
            bank.withdraw(account_no, amount)

        elif choice == "4":
            account_no = input("Account number: ")
            bank.check_balance(account_no)

        elif choice == "5":
            account_no = input("Account number: ")
            bank.show_transactions(account_no)

        elif choice == "6":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")
