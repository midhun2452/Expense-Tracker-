import csv
from datetime import datetime

expenses = []

# Add expense
def add_expense():
    try:
        date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(date, "%Y-%m-%d")

        category = input("Enter category: ").strip()

        if not category:
            print("Category cannot be empty!")
            return

        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        expense = {
            "date": date,
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount!")


# View all expenses
def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    print("\n--- All Expenses ---")

    for expense in expenses:
        print(expense)


# Calculate category totals
def category_summary():
    totals = {}

    for expense in expenses:
        category = expense["category"]

        if category in totals:
            totals[category] += expense["amount"]
        else:
            totals[category] = expense["amount"]

    print("\n--- Category Summary ---")

    for category, total in totals.items():
        print(category, ":", round(total, 2))


# Save expenses to CSV
def save_expenses():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["date", "category", "amount"]
        )

        writer.writeheader()
        writer.writerows(expenses)

    print("Expenses saved to expenses.csv")


# Main menu
while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category Summary")
    print("4. Save Expenses")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        category_summary()

    elif choice == "4":
        save_expenses()

    elif choice == "5":
        save_expenses()
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Try again.")