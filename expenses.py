import csv

file_name = "expenses.csv"

def add_expense():
    date = input("Enter date (dd-mm-yyyy): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    with open(file_name, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount])

    print("Expense added successfully!")

def view_expenses():
    try:
        with open(file_name, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
    except:
        print("No expenses found.")

def summary():
    total = 0
    categories = {}

    try:
        with open(file_name, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                amount = float(row[2])
                total += amount
                categories[row[1]] = categories.get(row[1], 0) + amount

        print("Total Expense:", total)
        print("Category Summary:", categories)

    except:
        print("No data found.")

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Summary")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        summary()
    elif choice == "4":
        break
