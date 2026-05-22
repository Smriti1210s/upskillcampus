
# Features:
# 1. Create Account
# 2. Login System
# 3. Deposit Money
# 4. Withdraw Money
# 5. Transfer Money
# 6. Check Balance
# 7. Transaction History
# 8. Change PIN
# 9. Interest Calculator
# 10. Mini Statement
# 11. File Handling
# 12. Admin Panel
# 13. Delete Account
# 14. Update Details
# 15. Persistent Data Storage
# ============================================================

import json
import os
import random
import datetime

DATA_FILE = "bank_data.json"
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "1234"

# ============================================================
# LOAD DATA
# ============================================================

def load_data():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as file:
            json.dump({}, file)

    with open(DATA_FILE, "r") as file:
        return json.load(file)

# ============================================================
# SAVE DATA
# ============================================================

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

# ============================================================
# GENERATE ACCOUNT NUMBER
# ============================================================

def generate_account_number(data):
    while True:
        acc_no = str(random.randint(100000, 999999))
        if acc_no not in data:
            return acc_no

# ============================================================
# DATE & TIME
# ============================================================

def current_time():
    return datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

# ============================================================
# CREATE ACCOUNT
# ============================================================

def create_account(data):
    print("\n========== CREATE ACCOUNT ==========")

    name = input("Enter Full Name: ")
    age = input("Enter Age: ")
    phone = input("Enter Phone Number: ")
    city = input("Enter City: ")

    pin = input("Create 4 Digit PIN: ")

    if len(pin) != 4 or not pin.isdigit():
        print("PIN must be exactly 4 digits")
        return

    acc_no = generate_account_number(data)

    data[acc_no] = {
        "name": name,
        "age": age,
        "phone": phone,
        "city": city,
        "pin": pin,
        "balance": 0,
        "transactions": []
    }

    save_data(data)

    print("\nAccount Created Successfully")
    print("Your Account Number:", acc_no)

# ============================================================
# LOGIN ACCOUNT
# ============================================================

def login(data):
    print("\n========== LOGIN ==========")

    acc_no = input("Enter Account Number: ")
    pin = input("Enter PIN: ")

    if acc_no in data and data[acc_no]["pin"] == pin:
        print("\nLogin Successful")
        user_menu(data, acc_no)
    else:
        print("Invalid Account Number or PIN")

# ============================================================
# CHECK BALANCE
# ============================================================

def check_balance(data, acc_no):
    print("\n========== BALANCE ==========")
    print("Current Balance: Rs.", data[acc_no]["balance"])

# ============================================================
# DEPOSIT MONEY
# ============================================================

def deposit_money(data, acc_no):
    print("\n========== DEPOSIT MONEY ==========")

    try:
        amount = float(input("Enter Amount to Deposit: Rs. "))

        if amount <= 0:
            print("Invalid Amount")
            return

        data[acc_no]["balance"] += amount

        transaction = {
            "type": "Deposit",
            "amount": amount,
            "time": current_time()
        }

        data[acc_no]["transactions"].append(transaction)

        save_data(data)

        print("Rs.", amount, "Deposited Successfully")

    except:
        print("Invalid Input")

# ============================================================
# WITHDRAW MONEY
# ============================================================

def withdraw_money(data, acc_no):
    print("\n========== WITHDRAW MONEY ==========")

    try:
        amount = float(input("Enter Amount to Withdraw: Rs. "))

        if amount <= 0:
            print("Invalid Amount")
            return

        if amount > data[acc_no]["balance"]:
            print("Insufficient Balance")
            return

        data[acc_no]["balance"] -= amount

        transaction = {
            "type": "Withdraw",
            "amount": amount,
            "time": current_time()
        }

        data[acc_no]["transactions"].append(transaction)

        save_data(data)

        print("Rs.", amount, "Withdrawn Successfully")

    except:
        print("Invalid Input")

# ============================================================
# TRANSFER MONEY
# ============================================================

def transfer_money(data, sender_acc):
    print("\n========== TRANSFER MONEY ==========")

    receiver_acc = input("Enter Receiver Account Number: ")

    if receiver_acc not in data:
        print("Receiver Account Not Found")
        return

    try:
        amount = float(input("Enter Amount to Transfer: Rs. "))

        if amount <= 0:
            print("Invalid Amount")
            return

        if amount > data[sender_acc]["balance"]:
            print("Insufficient Balance")
            return

        data[sender_acc]["balance"] -= amount
        data[receiver_acc]["balance"] += amount

        sender_transaction = {
            "type": "Transfer Sent",
            "amount": amount,
            "to": receiver_acc,
            "time": current_time()
        }

        receiver_transaction = {
            "type": "Transfer Received",
            "amount": amount,
            "from": sender_acc,
            "time": current_time()
        }

        data[sender_acc]["transactions"].append(sender_transaction)
        data[receiver_acc]["transactions"].append(receiver_transaction)

        save_data(data)

        print("Money Transferred Successfully")

    except:
        print("Invalid Input")

# ============================================================
# TRANSACTION HISTORY
# ============================================================

def transaction_history(data, acc_no):
    print("\n========== TRANSACTION HISTORY ==========")

    transactions = data[acc_no]["transactions"]

    if len(transactions) == 0:
        print("No Transactions Found")
        return

    for transaction in transactions:
        print("--------------------------------")

        for key, value in transaction.items():
            print(f"{key}: {value}")

# ============================================================
# CHANGE PIN
# ============================================================

def change_pin(data, acc_no):
    print("\n========== CHANGE PIN ==========")

    old_pin = input("Enter Old PIN: ")

    if old_pin != data[acc_no]["pin"]:
        print("Incorrect PIN")
        return

    new_pin = input("Enter New PIN: ")

    if len(new_pin) != 4 or not new_pin.isdigit():
        print("PIN Must Be 4 Digits")
        return

    data[acc_no]["pin"] = new_pin

    save_data(data)

    print("PIN Changed Successfully")

# ============================================================
# ACCOUNT DETAILS
# ============================================================

def account_details(data, acc_no):
    print("\n========== ACCOUNT DETAILS ==========")

    user = data[acc_no]

    print("Account Number:", acc_no)
    print("Name:", user["name"])
    print("Age:", user["age"])
    print("Phone:", user["phone"])
    print("City:", user["city"])
    print("Balance: Rs.", user["balance"])

# ============================================================
# UPDATE DETAILS
# ============================================================

def update_details(data, acc_no):
    print("\n========== UPDATE DETAILS ==========")

    print("1. Update Name")
    print("2. Update Phone")
    print("3. Update City")

    choice = input("Enter Choice: ")

    if choice == "1":
        new_name = input("Enter New Name: ")
        data[acc_no]["name"] = new_name
        print("Name Updated Successfully")

    elif choice == "2":
        new_phone = input("Enter New Phone Number: ")
        data[acc_no]["phone"] = new_phone
        print("Phone Updated Successfully")

    elif choice == "3":
        new_city = input("Enter New City: ")
        data[acc_no]["city"] = new_city
        print("City Updated Successfully")

    else:
        print("Invalid Choice")
        return

    save_data(data)

# ============================================================
# INTEREST CALCULATOR
# ============================================================

def interest_calculator():
    print("\n========== INTEREST CALCULATOR ==========")

    try:
        principal = float(input("Enter Principal Amount: "))
        rate = float(input("Enter Interest Rate (%): "))
        time = float(input("Enter Time (Years): "))

        simple_interest = (principal * rate * time) / 100

        print("Simple Interest = Rs.", simple_interest)
        print("Total Amount = Rs.", principal + simple_interest)

    except:
        print("Invalid Input")

# ============================================================
# MINI STATEMENT
# ============================================================

def mini_statement(data, acc_no):
    print("\n========== MINI STATEMENT ==========")

    transactions = data[acc_no]["transactions"][-5:]

    if len(transactions) == 0:
        print("No Transactions Found")
        return

    for transaction in transactions:
        print("--------------------------------")

        for key, value in transaction.items():
            print(f"{key}: {value}")

# ============================================================
# DELETE ACCOUNT
# ============================================================

def delete_account(data, acc_no):
    print("\n========== DELETE ACCOUNT ==========")

    confirm = input("Are You Sure? (yes/no): ").lower()

    if confirm == "yes":
        del data[acc_no]
        save_data(data)
        print("Account Deleted Successfully")
        return True

    else:
        print("Account Deletion Cancelled")
        return False

# ============================================================
# USER MENU
# ============================================================

def user_menu(data, acc_no):

    while True:

        print("\n====================================")
        print("         PYTHON BANK MENU")
        print("====================================")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transfer Money")
        print("5. Transaction History")
        print("6. Change PIN")
        print("7. Account Details")
        print("8. Update Details")
        print("9. Interest Calculator")
        print("10. Mini Statement")
        print("11. Delete Account")
        print("12. Logout")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            check_balance(data, acc_no)

        elif choice == "2":
            deposit_money(data, acc_no)

        elif choice == "3":
            withdraw_money(data, acc_no)

        elif choice == "4":
            transfer_money(data, acc_no)

        elif choice == "5":
            transaction_history(data, acc_no)

        elif choice == "6":
            change_pin(data, acc_no)

        elif choice == "7":
            account_details(data, acc_no)

        elif choice == "8":
            update_details(data, acc_no)

        elif choice == "9":
            interest_calculator()

        elif choice == "10":
            mini_statement(data, acc_no)

        elif choice == "11":
            deleted = delete_account(data, acc_no)

            if deleted:
                break

        elif choice == "12":
            print("Logged Out Successfully")
            break

        else:
            print("Invalid Choice")

# ============================================================
# ADMIN PANEL
# ============================================================

def admin_panel(data):
    print("\n========== ADMIN LOGIN ==========")

    username = input("Enter Admin Username: ")
    password = input("Enter Admin Password: ")

    if username != ADMIN_USERNAME or password != ADMIN_PASSWORD:
        print("Invalid Admin Credentials")
        return

    while True:

        print("\n====================================")
        print("            ADMIN PANEL")
        print("====================================")
        print("1. View All Accounts")
        print("2. Search Account")
        print("3. Total Bank Balance")
        print("4. Delete User Account")
        print("5. Exit Admin Panel")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            print("\n========== ALL ACCOUNTS ==========")

            if len(data) == 0:
                print("No Accounts Found")
                continue

            for acc_no, details in data.items():
                print("--------------------------------")
                print("Account Number:", acc_no)
                print("Name:", details["name"])
                print("Balance: Rs.", details["balance"])

        elif choice == "2":
            acc_no = input("Enter Account Number: ")

            if acc_no in data:
                details = data[acc_no]

                print("\n========== ACCOUNT FOUND ==========")
                print("Name:", details["name"])
                print("Age:", details["age"])
                print("Phone:", details["phone"])
                print("City:", details["city"])
                print("Balance: Rs.", details["balance"])

            else:
                print("Account Not Found")

        elif choice == "3":
            total = 0

            for acc in data:
                total += data[acc]["balance"]

            print("\nTotal Bank Balance = Rs.", total)

        elif choice == "4":
            acc_no = input("Enter Account Number to Delete: ")

            if acc_no in data:
                del data[acc_no]
                save_data(data)
                print("Account Deleted Successfully")

            else:
                print("Account Not Found")

        elif choice == "5":
            print("Exiting Admin Panel")
            break

        else:
            print("Invalid Choice")

# ============================================================
# ABOUT BANK
# ============================================================

def about_bank():
    print("\n====================================")
    print("         ABOUT PYTHON BANK")
    print("====================================")
    print("Python Bank is a console-based")
    print("banking management system project.")
    print("This project is made using Python.")
    print("It demonstrates:")
    print("- File Handling")
    print("- Functions")
    print("- Loops")
    print("- Conditions")
    print("- JSON Data Storage")
    print("- Real World Banking Logic")

# ============================================================
# MAIN MENU
# ============================================================

def main():

    data = load_data()

    while True:

        print("\n====================================")
        print("       WELCOME TO PYTHON BANK")
        print("====================================")
        print("1. Create Account")
        print("2. Login Account")
        print("3. Admin Panel")
        print("4. About Project")
        print("5. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            create_account(data)

        elif choice == "2":
            login(data)

        elif choice == "3":
            admin_panel(data)

        elif choice == "4":
            about_bank()

        elif choice == "5":
            print("\nThank You for Using Python Bank")
            print("Visit Again")
            break

        else:
            print("Invalid Choice")

# ============================================================
# START PROGRAM
# ============================================================

main()
