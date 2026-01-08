# test_expense.py
import unittest
from finance_tracker.expense import Expense

class TestExpense(unittest.TestCase):

    def test_to_dict(self):
        e = Expense("2026-01-08", 500, "Food", "Lunch")
        expected = {
            "date": "2026-01-08",
            "amount": 500,
            "category": "Food",
            "description": "Lunch"
        }
        self.assertEqual(e.to_dict(), expected)

    def test_amount_type(self):
        e = Expense("2026-01-08", 500, "Food", "Lunch")
        self.assertIsInstance(e.amount, (int, float))

if __name__ == "__main__":
    unittest.main()
