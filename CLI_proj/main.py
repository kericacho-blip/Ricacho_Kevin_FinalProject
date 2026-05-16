"""CLI interface for Expense Tracker."""
from manager import ExpenseManager
from expense import Expense

def main():
    manager = ExpenseManager()
    while True:
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search by Category")
        print("4. Monthly Summary")
        print("5. Save & Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            date = input("Date (YYYY-MM-DD): ")
            category = input("Category: ")
            amount = float(input("Amount: "))
            desc = input("Description: ")
            manager.add_expense(Expense(date, category, amount, desc))
        elif choice == "2":
            for e in manager.view_expenses():
                print(e)
        elif choice == "3":
            cat = input("Enter category: ")
            results = manager.search_by_category(cat)
            for e in results:
                print(e)
        elif choice == "4":
            summary = manager.monthly_summary()
            for cat, total in summary.items():
                print(f"{cat}: {total}")
        elif choice == "5":
            manager.save_to_csv()
            print("Expenses saved. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
