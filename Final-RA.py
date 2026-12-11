def menu():
    print("1. Add Expense")
    print("2. Delete Expense")
    print("3. View Expenses")
    print("4. Save Expenses")
    print("5. Exit")

    choice = int(input("Enter choice: "))
    return choice


def add_expense(names, amounts):
    name = input("Enter expense name: ")
    amount = float(input("Enter expense amount: "))

    names.append(name)
    amounts.append(amount)


def delete_expense(names, amounts):
    view_expenses(names, amounts)

    number = int(input("Enter expense number: "))

    if number >= 1 and number <= len(names):
        names.pop(number - 1)
        amounts.pop(number - 1)
        print("Expense deleted")
    else:
        print("Invalid number")


def view_expenses(names, amounts):
    total = 0

    for i in range(len(names)):
        print(i + 1, names[i], amounts[i])
        total = total + amounts[i]

    print("Total expenses:", total)


def save_expenses(names, amounts):
    file = open("expenses.txt", "w")
    total = 0

    for i in range(len(names)):
        file.write(names[i] + " " + str(amounts[i]) + "\n")
        total = total + amounts[i]

    file.write("Total expenses: " + str(total))
    file.close()

    print("Expenses saved")


def main():
    names = []
    amounts = []
    choice = 0

    while choice != 5:
        choice = menu()

        if choice == 1:
            add_expense(names, amounts)

        elif choice == 2:
            delete_expense(names, amounts)

        elif choice == 3:
            view_expenses(names, amounts)

        elif choice == 4:
            save_expenses(names, amounts)

        elif choice == 5:
            print("Goodbye")

        else:
            print("Invalid choice")


main()
