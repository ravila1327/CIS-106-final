def menu():
    print("\nPersonal Expense Tracker")
    print("1. Add Expense")
    print("2. Delete Expense")
    print("3. View Expenses")
    print("4. Save Expenses")
    print("5. Exit")

    choice = input("Enter selection: ")
    return choice


def add_expense(expenses):
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    expenses.append([name, amount])
    print("Expense added.")


def delete_expense(expenses):
    view_expenses(expenses)

    number = int(input("Enter expense number: "))

    if number >= 1 and number <= len(expenses):
        expenses.pop(number - 1)
        print("Expense deleted.")
    else:
        print("Invalid number.")


def view_expenses(expenses):
    total = 0
    number = 1

    for expense in expenses:
        print(number, expense[0], "$", expense[1])
        total = total + expense[1]
        number = number + 1

    print("Total Expenses: $", round(total, 2))


def save_expenses(expenses):
    file = open("expenses.txt", "w")
    total = 0

    for expense in expenses:
        file.write(expense[0] + " $" + str(expense[1]) + "\n")
        total = total + expense[1]

    file.write("Total Expenses: $" + str(round(total, 2)))
    file.close()

    print("Expenses saved.")


def main():
    expenses = []
    choice = ""

    while choice != "5":
        choice = menu()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            delete_expense(expenses)

        elif choice == "3":
            view_expenses(expenses)

        elif choice == "4":
            save_expenses(expenses)

        elif choice == "5":
            print("Goodbye.")

        else:
            print("Invalid selection.")


main()
