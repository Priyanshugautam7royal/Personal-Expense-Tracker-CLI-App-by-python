import os

FILE_NAME = "expenses.txt"

def add_expense():
    amount = input("Enter amount: ")
    category = input("Enter category (e.g., Food, Transport, Bills): ")
    description = input("Enter description: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{amount},{category},{description}\n")
    print("✅ Expense added successfully!\n")

def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses found.\n")
        return

    with open(FILE_NAME, "r") as file:
        lines = file.readlines()

    print("\n--- All Expenses ---")
    for i, line in enumerate(lines, 1):
        amount, category, description = line.strip().split(",")
        print(f"{i}. ₹{amount} | {category} | {description}")
    print()

def total_expense():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.\n")
        return

    total = 0
    with open(FILE_NAME, "r") as file:
        for line in file:
            amount = line.strip().split(",")[0]
            total += float(amount)
    print(f"\n💰 Total Expense: ₹{total}\n")

def main():
    while True:
        print("==== Personal Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
