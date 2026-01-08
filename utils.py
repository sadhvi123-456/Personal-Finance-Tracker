# utils.py

from datetime import datetime

def validate_date(date_text):
    """Validate date format as YYYY-MM-DD."""
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False
