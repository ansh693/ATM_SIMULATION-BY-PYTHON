from datetime import datetime
from tabulate import tabulate

expenses = []  # (description, amount, category, date)
categories = ["Food", "Travel", "Shopping", "Bills", "Other"]

def show_menu():
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Exit")

def choose_category():
    print("\nSelect a category:")
    for i, cat in enumerate(categories, start=1):
        print(f"{i}. {cat}")
    while True:
        choice = input("Enter category number: ")
        if choice.isdigit() and 1 <= int(choice) <= len(categories):
            return categories[int(choice) - 1]
        else:
            print("❌ Invalid choice. Please select a valid number.")

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == '1':
        desc = input("Enter expense description: ")
        try:
            amount = float(input("Enter amount: "))
            category = choose_category()
            date = datetime.now().strftime("%Y-%m-%d")
            expenses.append((desc, amount, category, date))
            print(f"✅ Added: {desc} - ₹{amount} [{category}] on {date}")
        except ValueError:
            print("❌ Invalid amount. Please enter a number.")

    elif choice == '2':
        if not expenses:
            print("No expenses recorded yet.")
        else:
            headers = ["Sr No.", "Date", "Description", "Amount (₹)", "Category"]
            table = []
            total = 0
            for i, (desc, amt, cat, date) in enumerate(expenses, start=1):
                table.append([i, date, desc, amt, cat])
                total += amt

            # Add styled TOTAL row
            table.append(["⭐", "", "⭐ TOTAL ⭐", total, "⭐"])

            print("\n--- Your Expenses ---")
            # colalign aligns each column: left, left, left, right, left
            print(tabulate(table, headers=headers, tablefmt="grid", colalign=("left","left","left","right","left")))

    elif choice == '3':
        if not expenses:
            print("No expenses recorded yet.")
        else:
            total = sum(amt for _, amt, _, _ in expenses)
            print(f"💰 Total Expenses: ₹{total}")

    elif choice == '4':
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
