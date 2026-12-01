"""
Personal Expense Tracker
------------------------
A menu-driven command-line application to record, manage, analyse
and track daily expenses. Data is stored permanently in expenses.csv.

Only the Python standard library is used (csv, datetime, os).
"""

import csv
import os
from datetime import datetime


# FILE SETUP

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXPENSES_FILE = os.path.join(BASE_DIR, "expenses.csv")
BUDGET_FILE = os.path.join(BASE_DIR, "budget.txt")

CSV_HEADERS = ["expense_id", "date", "category", "description", "amount"]
CURRENCY = "Rs."
LINE_WIDTH = 70


def ensure_files_exist():
    try:
        if not os.path.exists(EXPENSES_FILE):
            with open(EXPENSES_FILE, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(CSV_HEADERS)
    except OSError as error:
        print(f"Error: could not create {EXPENSES_FILE}: {error}")



#  DATA STORAGE 

def load_expenses():
    expenses = []
    try:
        with open(EXPENSES_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    expenses.append({
                        "expense_id": int(row["expense_id"]),
                        "date": row["date"],
                        "category": row["category"],
                        "description": row["description"],
                        "amount": float(row["amount"]),
                    })
                except (ValueError, KeyError, TypeError):
                    print("Warning: skipped a damaged row in expenses.csv")
    except FileNotFoundError:
        ensure_files_exist()
    except OSError as error:
        print(f"Error: could not read expenses file: {error}")
    return expenses


def save_expenses(expenses):
    try:
        with open(EXPENSES_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_HEADERS)
            writer.writeheader()
            for expense in expenses:
                writer.writerow(expense)
        return True
    except OSError as error:
        print(f"Error: could not save expenses: {error}")
        return False


def load_budget():
    try:
        with open(BUDGET_FILE, "r", encoding="utf-8") as file:
            return float(file.read().strip())
    except (FileNotFoundError, ValueError):
        return 0.0
    except OSError as error:
        print(f"Error: could not read budget file: {error}")
        return 0.0


def save_budget(budget):
    try:
        with open(BUDGET_FILE, "w", encoding="utf-8") as file:
            file.write(str(budget))
        return True
    except OSError as error:
        print(f"Error: could not save budget: {error}")
        return False


def generate_expense_id(expenses):
    if not expenses:
        return 1
    highest_id = max(expense["expense_id"] for expense in expenses)
    return highest_id + 1



# INPUT VALIDATION 

def get_valid_amount(prompt, allow_blank=False):
    while True:
        text = input(prompt).strip()
        if allow_blank and text == "":
            return None
        try:
            amount = float(text)
        except ValueError:
            print("Invalid input. Please enter a number, e.g. 250 or 99.50")
            continue
        if not (0 < amount <= 10000000):
            print("Amount must be greater than 0 (and not unrealistically large).")
            continue
        return round(amount, 2)


def get_non_empty_text(prompt, allow_blank=False):
    while True:
        text = input(prompt).strip()
        if text == "" and allow_blank:
            return None
        if text == "":
            print("This field cannot be empty. Please try again.")
            continue
        return text


def get_valid_date(prompt):
    while True:
        text = input(prompt).strip()
        try:
            datetime.strptime(text, "%Y-%m-%d")
            return text
        except ValueError:
            print("Invalid date. Use the format YYYY-MM-DD, e.g. 2026-11-29")


def get_valid_month(prompt):
    current_month = datetime.now().strftime("%Y-%m")
    while True:
        text = input(prompt).strip()
        if text == "":
            return current_month
        try:
            datetime.strptime(text, "%Y-%m")
            return text
        except ValueError:
            print("Invalid month. Use the format YYYY-MM, e.g. 2026-11")


def find_expense_by_id(expenses, expense_id):
    for expense in expenses:
        if expense["expense_id"] == expense_id:
            return expense
    return None


def ask_for_expense_id(expenses):
    try:
        expense_id = int(input("Enter the expense ID: ").strip())
    except ValueError:
        print("Invalid ID. Please enter a whole number.")
        return None

    expense = find_expense_by_id(expenses, expense_id)
    if expense is None:
        print(f"No expense found with ID {expense_id}.")
    return expense



# DISPLAY
def print_line(character="="):
    print(character * LINE_WIDTH)


def print_title(title):
    print()
    print_line("=")
    print(title.center(LINE_WIDTH))
    print_line("=")


def format_money(amount):
    return f"{CURRENCY} {amount:,.2f}"


def shorten(text, max_length):
    if len(text) > max_length:
        return text[:max_length - 3] + "..."
    return text


def print_expense_table(expenses):
    print_line("-")
    print(f"{'ID':<5}{'Date':<12}{'Category':<16}{'Description':<24}{'Amount':>13}")
    print_line("-")
    for expense in expenses:
        print(
            f"{expense['expense_id']:<5}"
            f"{expense['date']:<12}"
            f"{shorten(expense['category'], 14):<16}"
            f"{shorten(expense['description'], 22):<24}"
            f"{expense['amount']:>13,.2f}"
        )
    print_line("-")


def pause():
    input("\nPress Enter to return to the menu...")



#  BUDGET 
def show_budget_status(spent, budget):
    if budget <= 0:
        print("No monthly budget set yet. Use option 10 to set one.")
        return

    percentage_used = (spent / budget) * 100
    remaining = budget - spent

    print(f"Monthly budget : {format_money(budget)}")
    print(f"Spent          : {format_money(spent)} ({percentage_used:.1f}% of budget)")

    if spent > budget:
        print(f"ALERT: Budget exceeded by {format_money(abs(remaining))}!")
    elif percentage_used >= 80:
        print(f"WARNING: You have used {percentage_used:.1f}% of your budget. "
              f"Only {format_money(remaining)} left.")
    else:
        print(f"You are within your budget. {format_money(remaining)} left.")


def get_month_total(expenses, month):
    total = 0.0
    for expense in expenses:
        if expense["date"].startswith(month):
            total += expense["amount"]
    return total



# FEATURES

def show_welcome_screen():
    today = datetime.now().strftime("%A, %d %B %Y")
    print_line("=")
    print("PERSONAL EXPENSE TRACKER".center(LINE_WIDTH))
    print_line("=")
    print("Welcome! Track your spending, stay on budget.".center(LINE_WIDTH))
    print(f"Today: {today}".center(LINE_WIDTH))
    print_line("=")


def add_expense():
    print_title("ADD NEW EXPENSE")
    expenses = load_expenses()

    amount = get_valid_amount("Amount spent: ")
    category = get_non_empty_text("Category (e.g. Food, Travel): ").title()
    description = get_non_empty_text("Short description: ")

    new_expense = {
        "expense_id": generate_expense_id(expenses),
        "date": datetime.now().strftime("%Y-%m-%d"),  # current date, automatic
        "category": category,
        "description": description,
        "amount": amount,
    }
    expenses.append(new_expense)

    if save_expenses(expenses):
        print(f"\nExpense added successfully with ID {new_expense['expense_id']}.")
        current_month = datetime.now().strftime("%Y-%m")
        print()
        show_budget_status(get_month_total(expenses, current_month), load_budget())
    pause()


def view_all_expenses():
    print_title("ALL EXPENSES")
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded yet. Use option 1 to add one.")
    else:
        print_expense_table(expenses)
        print(f"Total records: {len(expenses)}")
    pause()


def search_expenses():
    print_title("SEARCH EXPENSES")
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        pause()
        return

    print("1. Search by expense ID")
    print("2. Search by category")
    print("3. Search by date")
    choice = input("Choose an option (1-3): ").strip()

    matches = []
    if choice == "1":
        try:
            search_id = int(input("Enter expense ID: ").strip())
        except ValueError:
            print("Invalid ID. Please enter a whole number.")
            pause()
            return
        for expense in expenses:
            if expense["expense_id"] == search_id:
                matches.append(expense)
    elif choice == "2":
        keyword = get_non_empty_text("Enter category to search: ").lower()
        for expense in expenses:
            if keyword in expense["category"].lower():
                matches.append(expense)
    elif choice == "3":
        search_date = get_valid_date("Enter date (YYYY-MM-DD): ")
        for expense in expenses:
            if expense["date"] == search_date:
                matches.append(expense)
    else:
        print("Invalid choice.")
        pause()
        return

    print()
    if matches:
        print_expense_table(matches)
        total = sum(expense["amount"] for expense in matches)
        print(f"Matches found: {len(matches)}   |   Total: {format_money(total)}")
    else:
        print("No matching expenses found.")
    pause()


def update_expense():
    print_title("UPDATE EXPENSE")
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        pause()
        return

    print_expense_table(expenses)
    expense = ask_for_expense_id(expenses)
    if expense is None:
        pause()
        return

    print("\nPress Enter to keep the current value.")
    print(f"Current category    : {expense['category']}")
    new_category = get_non_empty_text("New category: ", allow_blank=True)

    print(f"Current description : {expense['description']}")
    new_description = get_non_empty_text("New description: ", allow_blank=True)

    print(f"Current amount      : {expense['amount']:.2f}")
    new_amount = get_valid_amount("New amount: ", allow_blank=True)

    if new_category is not None:
        expense["category"] = new_category.title()
    if new_description is not None:
        expense["description"] = new_description
    if new_amount is not None:
        expense["amount"] = new_amount

    if save_expenses(expenses):
        print("\nExpense updated successfully.")
    pause()


def delete_expense():
    print_title("DELETE EXPENSE")
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        pause()
        return

    print_expense_table(expenses)
    expense = ask_for_expense_id(expenses)
    if expense is None:
        pause()
        return

    print(f"\nYou are about to delete: [{expense['expense_id']}] {expense['category']} - "
          f"{expense['description']} ({format_money(expense['amount'])})")
    confirmation = input("Are you sure? (y/n): ").strip().lower()

    if confirmation == "y":
        expenses.remove(expense)
        if save_expenses(expenses):
            print("Expense deleted successfully.")
    else:
        print("Deletion cancelled.")
    pause()


def show_total_summary():
    print_title("TOTAL EXPENSE SUMMARY")
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        pause()
        return

    total = sum(expense["amount"] for expense in expenses)
    highest = max(expenses, key=lambda expense: expense["amount"])
    lowest = min(expenses, key=lambda expense: expense["amount"])

    print(f"Total money spent  : {format_money(total)}")
    print(f"Number of expenses : {len(expenses)}")
    print(f"Highest expense    : {format_money(highest['amount'])} "
          f"({highest['category']} - {highest['description']}, {highest['date']})")
    print(f"Lowest expense     : {format_money(lowest['amount'])} "
          f"({lowest['category']} - {lowest['description']}, {lowest['date']})")
    pause()


def calculate_category_totals(expenses):
    category_totals = {}
    for expense in expenses:
        category = expense["category"]
        category_totals[category] = category_totals.get(category, 0.0) + expense["amount"]
    return category_totals


def show_category_analysis():
    print_title("CATEGORY-WISE ANALYSIS")
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        pause()
        return

    category_totals = calculate_category_totals(expenses)
    grand_total = sum(category_totals.values())

    print_line("-")
    print(f"{'Category':<22}{'Total':>16}{'Percentage':>14}")
    print_line("-")

    sorted_categories = sorted(category_totals.items(), key=lambda item: item[1], reverse=True)
    for category, amount in sorted_categories:
        percentage = (amount / grand_total) * 100
        print(f"{shorten(category, 20):<22}{amount:>16,.2f}{percentage:>13.1f}%")
    print_line("-")

    top_category, top_amount = sorted_categories[0]
    print(f"Highest spending category: {top_category} ({format_money(top_amount)})")
    pause()


def show_monthly_report():
    print_title("MONTHLY EXPENSE REPORT")
    expenses = load_expenses()

    month = get_valid_month("Enter month (YYYY-MM) or press Enter for current month: ")
    month_expenses = [expense for expense in expenses if expense["date"].startswith(month)]

    print(f"\nReport for {month}")
    if not month_expenses:
        print("No expenses recorded for this month.")
        pause()
        return

    print_expense_table(month_expenses)
    month_total = sum(expense["amount"] for expense in month_expenses)
    average = month_total / len(month_expenses)

    print(f"Total spent        : {format_money(month_total)}")
    print(f"Number of expenses : {len(month_expenses)}")
    print(f"Average per expense: {format_money(average)}")

    print("\nBreakdown by category:")
    for category, amount in calculate_category_totals(month_expenses).items():
        print(f"  {category:<20}{format_money(amount):>18}")

    print()
    show_budget_status(month_total, load_budget())
    pause()


def manage_budget():
    print_title("BUDGET MANAGEMENT")
    budget = load_budget()

    if budget > 0:
        print(f"Current monthly budget: {format_money(budget)}")
    else:
        print("No monthly budget set yet.")

    new_budget = get_valid_amount("Enter new monthly budget (or press Enter to keep): ",
                                  allow_blank=True)
    if new_budget is not None:
        if save_budget(new_budget):
            budget = new_budget
            print("Budget saved successfully.")

    print("\nThis month's status:")
    expenses = load_expenses()
    current_month = datetime.now().strftime("%Y-%m")
    show_budget_status(get_month_total(expenses, current_month), budget)
    pause()


def exit_program():
    print_title("THANK YOU")
    print("All your data has been saved to expenses.csv.")
    print("Goodbye, and keep tracking your spending!")
    print_line("=")

#  MAIN MENU
def show_menu():
    print_title("MAIN MENU")
    print(" 1. Add New Expense")
    print(" 2. View All Expenses")
    print(" 3. Search Expenses")
    print(" 4. Update Expense")
    print(" 5. Delete Expense")
    print(" 6. Total Expense Summary")
    print(" 7. Category-Wise Analysis")
    print(" 8. Monthly Expense Report")
    print(" 9. Budget Management")
    print("10. Exit")
    print_line("-")


def main():
    ensure_files_exist()
    show_welcome_screen()

    while True:
        show_menu()
        choice = input("Enter your choice (1-10): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all_expenses()
        elif choice == "3":
            search_expenses()
        elif choice == "4":
            update_expense()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            show_total_summary()
        elif choice == "7":
            show_category_analysis()
        elif choice == "8":
            show_monthly_report()
        elif choice == "9":
            manage_budget()
        elif choice == "10":
            exit_program()
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 10.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted. Your saved data is safe. Goodbye!")