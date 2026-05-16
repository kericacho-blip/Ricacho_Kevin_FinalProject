"""Handles expense storage and operations."""
import csv
from expense import Expense

class ExpenseManager:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def view_expenses(self):
        return self.expenses

    def search_by_category(self, category):
        return [e for e in self.expenses if e.category.lower() == category.lower()]

    def monthly_summary(self):
        summary = {}
        for e in self.expenses:
            summary[e.category] = summary.get(e.category, 0) + e.amount
        return summary

    def save_to_csv(self, filename="data/expenses.csv"):
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Amount", "Description"])
            for e in self.expenses:
                writer.writerow([e.date, e.category, e.amount, e.description])
