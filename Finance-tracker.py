import json
import os
from datetime import datetime

FILE_PATH = "expenses.json"

# ---------------- EXPENSE CLASS ----------------
class Expense:
    def __init__(self, date, amount, category, description):
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description

    def to_dict(self):
        return {
            "date": self.date,
            "amount": self.amount,
            "category": self.category,
            "description": self.description
        }


# ---------------- FILE HANDLING ----------------
def load_expenses():
    try:
        if not os.path.exists(FILE_PATH):
            return []
        with open(FILE_PATH, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        print("⚠ Error loading file. Starting with empty data.")
        return []


def save_expenses(expenses):
    try:
        with open(FILE_PATH, "w") as file:
            json.dump(expenses, file, indent=4)
    except IOError:
        print("⚠ Error saving data!")


# ---------------- REPORTS ----------------
def category_report(expenses):
    report = {}
    for e in expenses:
        cat = e["category"]
        report[cat] = report.get(cat, 0) + e["amount"]
    return report


# ---------------- MAIN APPLICATION ----------------
class FinanceTracker:
    def __init__(self):
        self.expenses = load_expenses()

    def add_expense(self):
        print("\n--- ADD NEW EXPENSE ---")
        try:
            date = input("Date (YYYY-MM-DD): ").strip()
            datetime.strptime(date, "%Y-%m-%d")  # validation
            amount = float(input("Amount: "))
            category = input("Category: ").strip()
            description = input("Description: ").strip()

            expense = Expense(date, amount, category, description)
            self.expenses.append(expense.to_dict())
            save_expenses(self.expenses)
            print("✅ Expense added successfully!")

        except ValueError:
            print("❌ Invalid input! Please try again.")

    def view_expenses(self):
        print("\n--- ALL EXPENSES ---")
        if not self.expenses:
            print("No expenses found.")
            return

        for i, e in enumerate(self.expenses, start=1):
            print(f"{i}. {e['date']} | ₹{e['amount']} | {e['category']} | {e['description']}")

    def view_category_report(self):
        print("\n--- CATEGORY REPORT ---")
        report = category_report(self.expenses)
        if not report:
            print("No data available.")
            return

        for cat, total in report.items():
            print(f"{cat}: ₹{total}")

    def run(self):
        print("=" * 50)
        print("        PERSONAL FINANCE TRACKER")
        print("=" * 50)

        while True:
            print("\n1. Add Expense")
            print("2. View Expenses")
            print("3. Category Report")
            print("0. Exit")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.view_expenses()
            elif choice == "3":
                self.view_category_report()
            elif choice == "0":
                print("👋 Thank you for using Finance Tracker!")
                break
            else:
                print("❌ Invalid choice!")


# ---------------- PROGRAM START ----------------
if __name__ == "__main__":
    app = FinanceTracker()
    app.run()
