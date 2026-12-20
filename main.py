
import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"

# Create CSV file if it doesn't exist
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Date", "Category", "Amount", "Note"])


# Read all expenses
def read_expenses():
    with open(FILE_NAME, "r", newline="") as file:
        return list(csv.DictReader(file))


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

        note = input("Enter note: ").strip()

        expenses = read_expenses()

        expense_id = max(
            [int(e["ID"]) for e in expenses],
            default=0
        ) + 1

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                expense_id, date, category, amount, note
            ])

        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount!")


# View all expenses
def view_expenses():
    expenses = read_expenses()

    if not expenses:
        print("No expenses found!")
        return

    print("\nID | Date | Category | Amount | Note")
    print("-" * 60)

    for e in expenses:
        print(
            e["ID"], e["Date"], e["Category"],
            e["Amount"], e["Note"], sep=" | "
        )


# Search expenses by category
def search_expense():
    category = input("Enter category to search: ").strip().lower()

    expenses = read_expenses()

    found = [
        e for e in expenses
        if e["Category"].lower() == category
    ]

    if found:
        for e in found:
            print(e)
    else:
        print("No matching expenses found!")


# Update expense
def update_expense():
    expenses = read_expenses()

    expense_id = input("Enter expense ID to update: ")

    for e in expenses:
        if e["ID"] == expense_id:
            try:
                new_amount = float(input("Enter new amount: "))

                if new_amount <= 0:
                    print("Amount must be positive!")
                    return

                e["Amount"] = str(new_amount)

                new_note = input("Enter new note: ")
                e["Note"] = new_note

                with open(FILE_NAME, "w", newline="") as file:
                    writer = csv.DictWriter(
                        file,
                        fieldnames=[
                            "ID", "Date", "Category",
                            "Amount", "Note"
                        ]
                    )
                    writer.writeheader()
                    writer.writerows(expenses)

                print("Expense updated successfully!")
                return

            except ValueError:
                print("Invalid amount!")
                return

    print("Expense ID not found!")


# Delete expense
def delete_expense():
    expenses = read_expenses()

    expense_id = input("Enter expense ID to delete: ")

    updated = [
        e for e in expenses
        if e["ID"] != expense_id
    ]

    if len(updated) == len(expenses):
        print("Expense ID not found!")
        return

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "ID", "Date", "Category", "Amount", "Note"
            ]
        )
        writer.writeheader()
        writer.writerows(updated)

    print("Expense deleted successfully!")


# Monthly summary
def monthly_summary():
    expenses = read_expenses()

    month = input("Enter month (YYYY-MM): ")

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format!")
        return

    monthly_expenses = [
        e for e in expenses
        if e["Date"].startswith(month)
    ]

    if not monthly_expenses:
        print("No expenses found for this month!")
        return

    total = 0
    categories = defaultdict(float)

    for e in monthly_expenses:
        amount = float(e["Amount"])
        total += amount
        categories[e["Category"]] += amount

    highest = max(
        monthly_expenses,
        key=lambda e: float(e["Amount"])
    )

    print("\nMONTHLY SUMMARY")
    print("-" * 30)
    print(f"Total Expenses: ₹{total:.2f}")

    print("\nCategory-wise Expenses:")

    for category, amount in categories.items():
        print(f"{category}: ₹{amount:.2f}")

    print(
        f"\nHighest Expense: {highest['Category']} "
        f"- ₹{float(highest['Amount']):.2f}"
    )


# Main menu
def main():
    initialize_file()

    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expense")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Monthly Summary")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_expense()

        elif choice == "4":
            update_expense()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            monthly_summary()

        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
