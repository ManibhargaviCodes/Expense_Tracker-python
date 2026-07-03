import csv
import os

FILE_NAME = "expenses.csv"

#---------------------- Create CSV file if not exists--------------------------
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Category", "Amount"])

#------------------------ Add Expense -----------------------------------
def add_expense():
    title = input("Enter Expense Title: ")
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: "))

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([title, category, amount])

    print("✅ Expense Added Successfully!")

#----------------------- View Expenses ------------------------------------
def view_expenses():
    print("\n------ Expense List ------")
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)

# ---------------------- Total Expense ---------------------------
def total_expense():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += float(row["Amount"])

    print(f"\n💰 Total Expense = ₹{total}")

# -------------------- Main Menu -------------------
while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
