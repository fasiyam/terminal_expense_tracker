# Terminal expense tracker
import csv
from pathlib import Path


# Storing the item in a list of dictionary
expenses_list = []

# Taking the input
while True:
    starter = input("Do you want to log expenses (y/n): ")

    # Printing total number of items entry
    total_entry = len(expenses_list)
    total_amount = sum(item["Expense"] for item in expenses_list)

    if starter.lower() == "n":
        print(f"Total entry {total_entry} which combines to {total_amount} BDT")
        break
    if starter.lower() == "y":
        expense_input = float(input("Enter expense amount: "))
        category_input = input("Enter category: ")
        item_input = input("Enter item name: ")

        expenses_list.append({
            "Expense": expense_input,
            "Category": category_input,
            "Item": item_input
        })


# convert list to string 
def convert_to_str(lst):
    for item in lst:
        for key, value in item.items():
            yield key, value

# Getting the filed names
keys = ["Expense", "Category", "Item"]


# Writing in a txt file
with open("expense.txt", "a", encoding="utf-8") as file:
    for key, value in convert_to_str(expenses_list):
        file.write(f"{key} : {value}\n")


# Write in a csv file 
csv_path = Path("expenses.csv")
needs_header = not csv_path.exists() or csv_path.stat().st_size == 0

with open("expenses.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=keys)
    if needs_header:
        writer.writeheader()
    writer.writerows(expenses_list)

