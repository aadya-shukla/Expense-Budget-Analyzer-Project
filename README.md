# Personal Expense and Budget Analyzer

Python Collaborative Project - Computational Thinking and Programming (2026CSAE100), Bennett University

**Team:** Aadya Shukla (S26CSEU2839), Vikarn Pratap (S26CSEU2832), Epparla Thanu Sri (S26CSEU2811)

**Faculty mentor:** Dr. Debajyoti Ghosh

## About
A menu-driven command-line program to record daily expenses, set monthly category budgets, and view spending reports with budget alerts. Data is saved in local files so it persists between runs.

## Requirements
- Python 3.8 or newer
- No external libraries (uses only csv, json, datetime, os, collections)

## How to run
1. Keep all files in one folder.
2. Open a terminal in that folder.
3. Run: `python expense_budget_analyzer.py`
4. Choose an option from the menu (1-7).

## Files
| File | Purpose |
|---|---|
| expense_budget_analyzer.py | Main program |
| expenses.csv | Sample expense data (created automatically if missing) |
| budgets.json | Sample monthly budgets (created automatically if missing) |
| README.md | This file |
| Project_Report.docx | Project documentation / report |
| Presentation.pptx | Project presentation |

## Menu options
1. Add expense - date (blank = today), category, amount, description
2. View all expenses - newest first
3. Delete an expense
4. Set monthly budget for a category
5. Monthly report - totals, percentages, text chart, budget status
6. Search expenses by keyword
7. Exit

## Try it
Run the program and choose option 5, then enter `2026-11` to see a report built from the sample data.

## Data format
- expenses.csv columns: date, category, amount, description
- budgets.json: category name mapped to its monthly limit

## Categories
Food, Travel, Shopping, Bills, Education, Entertainment, Health, Other
