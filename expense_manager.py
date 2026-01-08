# expense_manager.py

from .expense import Expense
from .file_handler import load_expenses, save_expenses

class ExpenseManager:
    """Manage a collection of expenses."""

    def __init__(self):
        self.expenses = load_expenses()

    def add_expense(self, date, amount, category, description):
        exp = Expense(date, amount, category, description)
        self.expenses.append(exp.to_dict())
        save_expenses(self.expenses)
