# test_file_handler.py
import unittest
import os
import json
from finance_tracker import file_handler

DATA_FILE = "data/expenses.json"

class TestFileHandler(unittest.TestCase):

    def setUp(self):
        # Backup existing file if any
        if os.path.exists(DATA_FILE):
            os.rename(DATA_FILE, DATA_FILE + ".bak")
        self.sample_expenses = [{"date": "2026-01-08", "amount": 100, "category": "Food", "description": "Test"}]

    def tearDown(self):
        # Remove test file
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)
        # Restore original backup
        if os.path.exists(DATA_FILE + ".bak"):
            os.rename(DATA_FILE + ".bak", DATA_FILE)

    def test_save_and_load_expenses(self):
        file_handler.save_expenses(self.sample_expenses)
        loaded = file_handler.load_expenses()
        self.assertEqual(loaded, self.sample_expenses)

    def test_backup_data_creates_folder(self):
        file_handler.backup_data()
        self.assertTrue(os.path.exists(file_handler.BACKUP_DIR))

if __name__ == "__main__":
    unittest.main()
