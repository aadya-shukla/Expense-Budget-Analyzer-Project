"""
Personal Expense and Budget Analyzer
Course : Computational Thinking and Programming (2026CSAE100)
Project: Python Collaborative Project
Team   : Aadya Shukla (S26CSEU2839)
         Vikarn Pratap (S26CSEU2832)
         Epparla Thanu Sri (S26CSEU2811)

Description
-----------
A menu-driven command-line application that lets a user record daily
expenses, set monthly budgets per category, and analyse spending with
summaries, budget alerts and simple text charts. Data is stored in
local files (expenses.csv and budgets.json) so it persists between runs.

Computational thinking used
---------------------------
Decomposition : each feature is its own function.
Pattern recognition : spending is grouped by month and category.
Abstraction : the user sees a simple menu, not the file handling.
Algorithms : validation loops, filtering, aggregation, sorting.
"""

import csv
import json
import os
from collections import defaultdict
from datetime import datetime

EXPENSE_FILE = "expenses.csv"
BUDGET_FILE = "budgets.json"
FIELDS = ["date", "category", "amount", "description"]
CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Education",
              "Entertainment", "Health", "Other"]


# ----------------------------------------------------------------------
# File handling
# ----------------------------------------------------------------------
def load_expenses():
    """Read all expenses from the CSV file into a list of dictionaries."""
    expenses = []
    if not os.path.exists(EXPENSE_FILE):
        return expenses
    with open(EXPENSE_FILE, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                row["amount"] = float(row["amount"])
                expenses.append(row)
            except (ValueError, KeyError):
                continue  # skip corrupted rows instead of crashing
    return expenses


def save_expenses(expenses):
    """Write the full list of expenses back to the CSV file."""
    with open(EXPENSE_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def load_budgets():
    """Read monthly budgets (category -> limit) from the JSON file."""
    if not os.path.exists(BUDGET_FILE):
        return {}
    try:
        with open(BUDGET_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}


def save_budgets(budgets):
    with open(BUDGET_FILE, "w", encoding="utf-8") as f:
        json.dump(budgets, f, indent=2)


# ----------------------------------------------------------------------
# Input helpers (validation)
# ----------------------------------------------------------------------
def ask_amount(prompt):
    """Keep asking until the user enters a positive number."""
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return round(value, 2)
            print("  Amount must be greater than zero.")
        except ValueError:
            print("  Please enter a valid number.")


def ask_date(prompt):
    """Ask for a date in YYYY-MM-DD format; blank means today."""
    while True:
        text = input(prompt).strip()
        if not text:
            return datetime.now().strftime("%Y-%m-%d")
        try:
            return datetime.strptime(text, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("  Use the format YYYY-MM-DD (example: 2026-11-26).")


def ask_category():
    """Show the category list and return the chosen category."""
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"  {i}. {cat}")
    while True:
        choice = input("Choose category number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print("  Invalid choice, try again.")


def ask_month(prompt):
    """Ask for a month as YYYY-MM; blank means the current month."""
    while True:
        text = input(prompt).strip()
        if not text:
            return datetime.now().strftime("%Y-%m")
        try:
            return datetime.strptime(text, "%Y-%m").strftime("%Y-%m")
        except ValueError:
            print("  Use the format YYYY-MM (example: 2026-11).")


# ----------------------------------------------------------------------
# Core features
# ----------------------------------------------------------------------
def add_expense(expenses, budgets):
    print("\n--- Add Expense ---")
    date = ask_date("Date (YYYY-MM-DD, blank = today): ")
    category = ask_category()
    amount = ask_amount("Amount (Rs): ")
    description = input("Description: ").strip() or "-"
    expenses.append({"date": date, "category": category,
                     "amount": amount, "description": description})
    save_expenses(expenses)
    print("Expense saved.")

    # Instant budget check for that month and category
    month = date[:7]
    spent = sum(e["amount"] for e in expenses
                if e["date"].startswith(month) and e["category"] == category)
    limit = budgets.get(category)
    if limit:
        if spent > limit:
            print(f"WARNING: {category} is over budget for {month} "
                  f"(Rs {spent:.2f} / Rs {limit:.2f}).")
        elif spent >= 0.8 * limit:
            print(f"Heads up: you have used {spent / limit * 100:.0f}% of your "
                  f"{category} budget for {month}.")


def view_expenses(expenses):
    print("\n--- All Expenses (newest first) ---")
    if not expenses:
        print("No expenses recorded yet.")
        return
    ordered = sorted(expenses, key=lambda e: e["date"], reverse=True)
    print(f"{'No.':<5}{'Date':<12}{'Category':<15}{'Amount':>10}  Description")
    for i, e in enumerate(ordered, 1):
        print(f"{i:<5}{e['date']:<12}{e['category']:<15}"
              f"{e['amount']:>10.2f}  {e['description']}")
    print(f"\nTotal records: {len(ordered)}")


def delete_expense(expenses):
    print("\n--- Delete Expense ---")
    if not expenses:
        print("Nothing to delete.")
        return
    ordered = sorted(expenses, key=lambda e: e["date"], reverse=True)
    view_expenses(ordered)
    choice = input("Enter the number to delete (blank to cancel): ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(ordered):
        target = ordered[int(choice) - 1]
        expenses.remove(target)
        save_expenses(expenses)
        print("Expense deleted.")
    else:
        print("Cancelled.")


def set_budget(budgets):
    print("\n--- Set Monthly Budget ---")
    category = ask_category()
    budgets[category] = ask_amount(f"Monthly budget for {category} (Rs): ")
    save_budgets(budgets)
    print("Budget saved.")


def text_bar(value, maximum, width=25):
    """Return a simple bar made of # characters."""
    if maximum <= 0:
        return ""
    return "#" * max(1, round(value / maximum * width)) if value > 0 else ""


def monthly_report(expenses, budgets):
    print("\n--- Monthly Report ---")
    month = ask_month("Month (YYYY-MM, blank = current): ")
    totals = defaultdict(float)
    for e in expenses:
        if e["date"].startswith(month):
            totals[e["category"]] += e["amount"]

    if not totals:
        print(f"No expenses found for {month}.")
        return

    grand_total = sum(totals.values())
    biggest = max(totals.values())
    print(f"\nSpending summary for {month}")
    print("-" * 62)
    for cat, amt in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        share = amt / grand_total * 100
        print(f"{cat:<15}Rs {amt:>9.2f}  {share:>5.1f}%  {text_bar(amt, biggest)}")
    print("-" * 62)
    print(f"{'TOTAL':<15}Rs {grand_total:>9.2f}")

    if budgets:
        print("\nBudget status")
        for cat, limit in budgets.items():
            spent = totals.get(cat, 0.0)
            remaining = limit - spent
            if spent > limit:
                status = f"OVER by Rs {-remaining:.2f}"
            else:
                status = f"Rs {remaining:.2f} left"
            print(f"{cat:<15}Rs {spent:>9.2f} / Rs {limit:>9.2f}  {status}")

    days = len({e["date"] for e in expenses if e["date"].startswith(month)})
    print(f"\nAverage spend per active day: Rs {grand_total / days:.2f}")
    top = max(expenses, key=lambda e: e["amount"] if e["date"].startswith(month) else -1)
    print(f"Largest single expense: Rs {top['amount']:.2f} "
          f"({top['category']}, {top['description']}, {top['date']})")


def search_expenses(expenses):
    print("\n--- Search Expenses ---")
    keyword = input("Keyword (matches description or category): ").strip().lower()
    results = [e for e in expenses
               if keyword in e["description"].lower()
               or keyword in e["category"].lower()]
    if not results:
        print("No matching expenses.")
        return
    for e in sorted(results, key=lambda e: e["date"], reverse=True):
        print(f"{e['date']}  {e['category']:<14}Rs {e['amount']:>8.2f}  {e['description']}")
    print(f"\n{len(results)} match(es), total Rs {sum(e['amount'] for e in results):.2f}")


# ----------------------------------------------------------------------
# Main menu
# ----------------------------------------------------------------------
MENU = """
==== Personal Expense and Budget Analyzer ====
1. Add expense
2. View all expenses
3. Delete an expense
4. Set monthly budget
5. Monthly report
6. Search expenses
7. Exit
"""


def main():
    expenses = load_expenses()
    budgets = load_budgets()
    while True:
        print(MENU)
        choice = input("Enter your choice (1-7): ").strip()
        if choice == "1":
            add_expense(expenses, budgets)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            set_budget(budgets)
        elif choice == "5":
            monthly_report(expenses, budgets)
        elif choice == "6":
            search_expenses(expenses)
        elif choice == "7":
            print("Goodbye! Your data has been saved.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
