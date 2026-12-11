def menu():
    print("\nPersonal Expense Tracker")
    print("1. Add Expense")
    print("2. Delete Expense")
    print("3. View Expenses")
    print("4. Save Expenses")
    print("5. Exit")

    return input("Enter selection: ")


def add_expense(expenses):
    description = input("Enter description: ")
    category = input("Enter category: ")

    try:
        amount = float(input("Enter amount: "))

        if amount > 0:
            expenses.append([description, category, amount])
            print("Expense added.")
        else:
            print("Amount must be greater than zero.")

    except ValueError:
        print("Invalid amount.")


def delete_expense(expenses):
    if len(expenses) == 0:
        print("No expenses to delete.")
    else:
        view_expenses(expenses)

        try:
            number = int(input("Enter expense number: "))

            if 1 <= number <= len(expenses):
                expenses.pop(number - 1)
                print("Expense deleted.")
            else:
                print("Invalid expense number.")

        except ValueError:
            print("Invalid input.")


def view_expenses(expenses):
    total = 0

    print("\nExpense Report")
    print(f"{'No.':<5}{'Description':<20}{'Category':<20}{'Amount':>10}")
    print("-" * 55)

    for i in range(len(expenses)):
        description = expenses[i][0]
        category = expenses[i][1]
        amount = expenses[i][2]

        print(f"{i + 1:<5}{description:<20}{category:<20}${amount:>9.2f}")

        total = total + amount

    print("-" * 55)
    print(f"Total Expenses: ${total:.2f}")


def save_expenses(expenses):
    total = 0

    with open("expenses.txt", "w") as file:
        file.write("Personal Expense Report\n\n")

        for expense in expenses:
            description = expense[0]
            category = expense[1]
            amount = expense[2]

            file.write(f"{description}, {category}, ${amount:.2f}\n")

            total = total + amount

        file.write(f"\nTotal Expenses: ${total:.2f}")

    print("Expenses saved to expenses.txt.")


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
            print("Exiting Expense Tracker.")

        else:
            print("Invalid selection.")


main()
