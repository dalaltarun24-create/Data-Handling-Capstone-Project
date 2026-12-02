"""
Daily Expense Tracker
Student: Avni Nagar
Roll No.: 2601201029
Course: BCA (AI and DS)
University: K. R. Mangalam University
Faculty Guide: Ms. Aarti Ma'am

Run: python main.py
"""

import csv
from pathlib import Path
from collections import defaultdict
import matplotlib.pyplot as plt

# Keep files in the same folder as this Python program
PROJECT_FOLDER = Path(__file__).parent
CSV_FILE = PROJECT_FOLDER / "expenses.csv"
CHART_FILE = PROJECT_FOLDER / "expense_chart.png"


def load_expenses():
    """Read expense records from the CSV file."""
    expenses = []

    if not CSV_FILE.exists():
        print("Error: expenses.csv was not found.")
        return expenses

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_columns = {"date", "category", "description", "amount"}
        if not required_columns.issubset(reader.fieldnames or []):
            print("Error: CSV must contain date, category, description and amount.")
            return expenses

        for row_number, row in enumerate(reader, start=2):
            try:
                amount = float(row["amount"])
                if amount < 0:
                    print(f"Skipping row {row_number}: amount cannot be negative.")
                    continue

                expenses.append({
                    "date": row["date"].strip(),
                    "category": row["category"].strip().title(),
                    "description": row["description"].strip(),
                    "amount": amount
                })
            except (ValueError, TypeError):
                print(f"Skipping row {row_number}: amount is not a valid number.")

    return expenses


def show_report(expenses):
    """Display total spending and category-wise spending."""
    if not expenses:
        print("No valid expense records found.")
        return {}

    total = sum(item["amount"] for item in expenses)
    category_totals = defaultdict(float)

    for item in expenses:
        category_totals[item["category"]] += item["amount"]

    print("\n========== DAILY EXPENSE REPORT ==========")
    print(f"Total spending: Rs. {total:.2f}")
    print("\nSpending by category:")

    for category, amount in sorted(category_totals.items()):
        print(f"{category}: Rs. {amount:.2f}")

    print("\nExpense records:")
    print("-" * 65)
    print(f"{'Date':<14}{'Category':<14}{'Description':<22}{'Amount':>12}")
    print("-" * 65)
    for item in expenses:
        print(
            f"{item['date']:<14}"
            f"{item['category']:<14}"
            f"{item['description']:<22}"
            f"{item['amount']:>12.2f}"
        )
    print("-" * 65)

    return dict(category_totals)


def create_chart(category_totals):
    """Create and save a bar chart of spending by category."""
    if not category_totals:
        return

    categories = list(category_totals.keys())
    amounts = list(category_totals.values())

    plt.figure(figsize=(8, 5))
    plt.bar(categories, amounts)
    plt.title("Daily Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount spent (Rs.)")
    plt.tight_layout()
    plt.savefig(CHART_FILE)
    print(f"\nChart saved as: {CHART_FILE.name}")
    plt.show()


def main():
    print("Welcome to the Daily Expense Tracker!")
    expenses = load_expenses()
    category_totals = show_report(expenses)
    create_chart(category_totals)


if __name__ == "__main__":
    main()
