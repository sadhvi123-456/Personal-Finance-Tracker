# main.py

from .expense_manager import ExpenseManager
from .reports import category_report
from .utils import validate_date

def main():
    manager = ExpenseManager()

    while True:
        print("\n=== PERSONAL FINANCE TRACKER ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Category Report")
        print("4. Backup Data")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            date = input("Date (YYYY-MM-DD): ").strip()
            if not validate_date(date):
                print("❌ Invalid date format.")
                continue
            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("❌ Invalid amount.")
                continue
            category = input("Category: ").strip()
            description = input("Description: ").strip()
            manager.add_expense(date, amount, category, description)
            print("✅ Expense added.")
        elif choice == "2":
            if not manager.expenses:
                print("No expenses yet.")
                continue
            for i, e in enumerate(manager.expenses, 1):
                print(f"{i}. {e['date']} | ₹{e['amount']} | {e['category']} | {e['description']}")
        elif choice == "3":
            report = category_report(manager.expenses)
            for cat, total in report.items():
                print(f"{cat}: ₹{total}")
        elif choice == "4":
            from .file_handler import backup_data
            backup_data()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("❌ Invalid choice.")
