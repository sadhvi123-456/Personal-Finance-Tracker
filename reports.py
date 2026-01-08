# reports.py

def category_report(expenses):
    """
    Generate a report with total amount per category.
    Returns a dictionary {category: total_amount}
    """
    report = {}
    for e in expenses:
        cat = e["category"]
        report[cat] = report.get(cat, 0) + e["amount"]
    return report
