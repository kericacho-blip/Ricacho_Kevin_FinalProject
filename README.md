This applicatiton solves a simple but important problem, helping users record and analyze their personal expenses in a quick command-line format.
# Expense Tracker CLI
A Python-based command-line expense tracker for recording, reviewing, and exporting personal expenses. The repository includes:

- main.py — CLI entrypoint and menu-driven user interaction
- manager.py — ExpenseManager for storing expenses, searching by category, and generating summaries
- expense.py — Expense model for date, category, amount, and description
- data/expenses.csv — CSV file target for saved expense records

# Features

- Add expense records with:
  - date (`YYYY-MM-DD`)
  - category
  - amount
  - description
- Display all expenses entered during the current session
- Search expenses by category name
- Compute a simple category summary of totals
- Save expense data to `data/expenses.csv on exit

# Run the CLI application:

bash
python main.py


Example session:

text
Expense Tracker
1. Add Expense
2. View All Expenses
3. Search by Category
4. Monthly Summary
5. Save & Exit
Enter choice: 1
Date (YYYY-MM-DD): 2026-05-16
Category: Groceries
Amount: 42.50
Description: Weekly market

View expenses:


Enter choice: 2
2026-05-16 | Groceries | 42.5 | Weekly market


Search by category:

Enter choice: 3
Enter category: Groceries
2026-05-16 | Groceries | 42.5 | Weekly market


Display a category summary:

Enter choice: 4
Groceries: 42.5


Save and exit:

Enter choice: 5
Expenses saved. Goodbye!


# Demo Video

A demo of the CLI in action is available on YouTube:

[Watch the Expense Tracker demo](https://youtu.be/hbkSeqW3sNU?si=tZMheHrsjZhWekB2)


# Main Menu

Expense Tracker
1. Add Expense
2. View All Expenses
3. Search by Category
4. Monthly Summary
5. Save & Exit


# Notes
 The application uses only Python standard library modules.

