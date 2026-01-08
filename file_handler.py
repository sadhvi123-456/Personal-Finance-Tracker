# file_handler.py

import json
import os
import shutil

DATA_FILE = "data/expenses.json"
BACKUP_DIR = "data/backup"

def load_expenses():
    """Load expenses from JSON file, return as a list."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (IOError, json.JSONDecodeError):
        print("⚠ Error loading file, starting with empty data.")
        return []

def save_expenses(expenses):
    """Save a list of expenses to JSON file."""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(expenses, f, indent=4)
    except IOError:
        print("⚠ Error saving data!")

def backup_data():
    """Create a backup of the expenses JSON file."""
    if not os.path.exists(BACKUP_DIR):
        os.makedirs(BACKUP_DIR)
    try:
        shutil.copy(DATA_FILE, BACKUP_DIR)
        print("✅ Backup created successfully.")
    except IOError:
        print("⚠ Backup failed.")
