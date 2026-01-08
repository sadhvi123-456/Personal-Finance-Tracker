Personal Finance Tracker (Project-4)

This is my Week-4 Python project!
It is a menu-driven finance tracking application that allows users to record daily expenses, store them permanently using files, and generate category-wise reports.

The project focuses mainly on File Handling concepts in Python.

📘 What I Learned

File Handling: Reading from and writing to JSON files

Dictionaries & Lists: Storing structured expense data

Classes & Objects: Representing expense data properly

Functions: Separating logic into reusable components

Error Handling: Using try-except for file and input validation

Loops: Creating a menu-driven application

Date Validation: Using datetime for correct date format

✨ Features

Add new expenses with date, amount, category, and description

View all saved expenses

Generate category-wise expense reports

Persistent storage using expenses.json

Handles missing or corrupted files safely

Simple and user-friendly console menu

▶️ How to Run This Program
Step 1

Make sure Python is installed on your computer.

Step 2

Save your program as:

finance_tracker.py

Step 3

Create a folder on Desktop and name it:

week4project

Step 4

Place finance_tracker.py inside that folder.

Step 5

Open Command Prompt

Navigate to the project folder:

cd C:\Users\madan\OneDrive\Desktop\week4project


Run the program:

python finance_tracker.py

🖥 Sample Output
==================================================
        PERSONAL FINANCE TRACKER
==================================================

1. Add Expense
2. View Expenses
3. Category Report
0. Exit

Adding an Expense
Date (YYYY-MM-DD): 2026-01-05
Amount: 500
Category: Food
Description: Lunch
Expense added successfully!

Viewing Expenses
1. 2026-01-05 | ₹500 | Food | Lunch

Category Report
Food: ₹500
Travel: ₹1200

📊 File Used
expenses.json


This file stores all expense records permanently so data is not lost when the program exits.

⚠ Challenges & Solutions
Challenge 1: Handling missing expense file

Problem: Program crashes if file doesn’t exist
Solution: Used os.path.exists() to create/load safely

Challenge 2: Invalid user input

Problem: Users may enter invalid numbers or dates
Solution: Used try-except and datetime.strptime()

Challenge 3: Organizing multiple features

Problem: Code becomes messy in a single block
Solution: Used classes and functions for better structure

Challenge 4: Persistent data storage

Problem: Data lost after program ends
Solution: Used JSON file handling (json.load, json.dump)