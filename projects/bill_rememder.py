import csv
import os
from datetime import datetime, date, timedelta

CSV_FILE = 'bills.csv'

def create_csv_if_not_exists():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['name', 'amount', 'due_date'])
        print("✅ bills.csv created!")
    else:
        print("📄 bills.csv already exists")

create_csv_if_not_exists()


def add_bill():
    name = input("Enter bill name (like Netflix, Electricity): ").strip()
    amount = input("Enter amount (in ₹): ").strip()
    due_date = input("Enter due date (YYYY-MM-DD): ").strip()

    # Basic date validation
    try:
        datetime.strptime(due_date, "%Y-%m-%d").date()
    except ValueError:
        print("❌ Invalid date format. Use YYYY-MM-DD (e.g. 2025-10-20). Bill not added.")
        return

    with open(CSV_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([name, amount, due_date])

    print(f"✅ Bill '{name}' added successfully!")

def list_bills():
    if not os.path.exists(CSV_FILE):
        print("⚠️ No bills found. Add one first.")
        return

    with open(CSV_FILE, 'r', newline='') as f:
        reader = csv.reader(f)
        rows = list(reader)

    if len(rows) <= 1:
        print("⚠️ No bills stored yet. Use 'Add new bill' to add one.")
        return

    header = rows[0]
    data = rows[1:]

    col_widths = [len(h) for h in header]
    for row in data:
        for i, cell in enumerate(row):
            if len(cell) > col_widths[i]:
                col_widths[i] = len(cell)

    header_line = " | ".join(h.ljust(col_widths[i]) for i, h in enumerate(header))
    sep_line = "-+-".join("-" * col_widths[i] for i in range(len(header)))
    print("\n" + header_line)
    print(sep_line)

    for r in data:
        print(" | ".join(r[i].ljust(col_widths[i]) for i in range(len(header))))
    print(f"\nTotal bills: {len(data)}")

# ---- NEW: due checker ----
def bills_due_in(days=7):
    """Return list of (name, amount, due_date_str) due within `days` from today."""
    if not os.path.exists(CSV_FILE):
        print("⚠️ No bills found. Add one first.")
        return []

    today = date.today()
    deadline = today + timedelta(days=days)
    due_list = []

    with open(CSV_FILE, 'r', newline='') as f:
        reader = csv.reader(f)
        next(reader, None)  # skip header
        for row in reader:
            if len(row) < 3:
                continue  # skip malformed rows
            name, amount, due_date_str = row[0].strip(), row[1].strip(), row[2].strip()
            try:
                due_date_obj = datetime.strptime(due_date_str, "%Y-%m-%d").date()
            except ValueError:
                print(f"⚠️ Skipping '{name}': invalid date '{due_date_str}' (expected YYYY-MM-DD).")
                continue

            if today <= due_date_obj <= deadline:
                days_left = (due_date_obj - today).days
                due_list.append((name, amount, due_date_str, days_left))

    return due_list

def show_due_menu():
    try:
        n = int(input("Show bills due in next N days (enter N, e.g. 7): ").strip())
    except ValueError:
        print("❌ Please enter a valid integer for N.")
        return

    due = bills_due_in(n)
    if not due:
        print(f"✅ No bills due in the next {n} days.")
        return

    print(f"\nBills due in next {n} days (today = {date.today()}):")
    print("name | amount | due_date | days_left")
    print("-----+--------+----------+----------")
    for name, amount, due_date_str, days_left in due:
        print(f"{name} | {amount} | {due_date_str} | {days_left} day(s) left")
    print(f"\nTotal due: {len(due)}")

def main():
    create_csv_if_not_exists()

    while True:
        print("\n--- BILL REMINDER MENU ---")
        print("1. Add new bill")
        print("2. View all bills")
        print("3. Show bills due soon")
        print("4. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            add_bill()
        elif choice == '2':
            list_bills()
        elif choice == '3':
            show_due_menu()
        elif choice == '4':
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()