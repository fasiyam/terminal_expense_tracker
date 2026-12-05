# Terminal Expense Tracker

A lightweight command-line Python application for logging daily expenses and saving them to local CSV and text files.

## Features

- Log multiple expenses in a single session (amount in BDT, category, and item name)
- Automatically calculates total entries and total spending at the end of a session
- Appends records to `expenses.csv` (writes headers only when the file is created for the first time)
- Saves a readable log to `expense.txt`

## Requirements

- Python 3.15.2 (uses only built-in standard library modules: `csv` and `pathlib`)

## How to Run

1. Clone the repository or download the script.
2. Run the script from your terminal:

```bash
python expense_tracker.py

Do you want to log expenses (y/n): y
Enter expense amount: 120
Enter category: Food
Enter item name: Lunch
Do you want to log expenses (y/n): n
Total entry 1 which combines to 120.0 BDT
```
