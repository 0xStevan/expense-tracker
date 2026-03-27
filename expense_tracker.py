import json
import os

FILENAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(FILENAME, "w") as f:
        json.dump(expenses, f)

def add_expense(expenses):
    name = input("What did you spend on? ")
    amount = float(input("How much did it cost? "))
    expenses.append({"name": name, "amount": amount})
    save_expenses(expenses)
    print("Expense added!")

def view_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet!")
        return
    for i, expense in enumerate(expenses, 1):
        print(f" {i}. {expense['name']} - ${expense['amount']:.2f}")
    total = sum(expense['amount'] for expense in expenses)
    print(f"\n Total: ${total:.2f}")

def remove_expense(expenses):
    view_expenses(expenses)
    if len(expenses) == 0:
        return
    num = int(input("Enter expense number to remove: "))
    if 1 <= num <= len(expenses):
        removed = expenses.pop(num - 1)
        save_expenses(expenses)
        print(f"Removed: {removed['name']}")
    else:
        print("Invalid number.")

def main():
    expenses = load_expenses()
    while True:
        print("\n1. Add expense")
        print("2. View expenses")
        print("3. Remove expense")
        print("4. Quit")
        choice = input("Choose an option: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            remove_expense(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")

if __name__ == "__main__":
    main()