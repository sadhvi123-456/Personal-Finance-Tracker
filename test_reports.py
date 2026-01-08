# test_reports.py
import unittest
from finance_tracker import reports

class TestReports(unittest.TestCase):

    def setUp(self):
        self.expenses = [
            {"date": "2026-01-08", "amount": 100, "category": "Food", "description": "Lunch"},
            {"date": "2026-01-08", "amount": 200, "category": "Transport", "description": "Bus"},
            {"date": "2026-01-08", "amount": 150, "category": "Food", "description": "Dinner"},
        ]

    def test_category_report(self):
        report = reports.category_report(self.expenses)
        expected = {"Food": 250, "Transport": 200}
        self.assertEqual(report, expected)

if __name__ == "__main__":
    unittest.main()
