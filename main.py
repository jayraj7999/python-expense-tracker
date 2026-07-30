from datetime import datetime

from database import (
    create_table,
    add_transaction,
    get_transactions,
    delete_transaction
)

from reports import (
    show_summary,
    category_report,
    monthly_report,
    plot_expenses,
    plot_income_vs_expense
)


def print_header():
    print("\n" + "=" * 50)
    print("         PERSONAL EXPENSE TRACKER")
    print("=" * 50)


def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: $"))

            if amount <= 0:
                print("Amount must be greater than 0.")
                continue

            return amount

        except ValueError:
            print("Please enter a valid number.")


def get_date():
    while True:
        date = input(
            "Enter date (YYYY-MM-DD) or press Enter for today: "
        ).strip()

        if not date:
            return datetime.now().strftime("%Y-%m-%d")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Invalid date. Example: 2026-07-30")


def add_new_transaction(transaction_type):
    print(f"\n--- Add {transaction_type} ---")

    amount = get_amount()

    category = input("Enter category: ").strip()

    if not category:
        category = "Other"

    description = input("Enter description: ").strip()

    date = get_date()

    add_transaction(
        transaction_type,
        amount,
        category,
        description,
        date
    )

    print(f"\n{transaction_type} added successfully!")


def view_transactions():
    transactions = get_transactions()

    if not transactions:
        print("\nNo transactions found.")
        return

    print("\n" + "=" * 90)
    print(
        f"{'ID':<5}"
        f"{'Type':<12}"
        f"{'Amount':<15}"
        f"{'Category':<18}"
        f"{'Description':<25}"
        f"{'Date':<12}"
    )
    print("=" * 90)

    for transaction in transactions:
        transaction_id = transaction[0]
        transaction_type = transaction[1]
        amount = transaction[2]
        category = transaction[3]
        description = transaction[4] or "-"
        date = transaction[5]

        print(
            f"{transaction_id:<5}"
            f"{transaction_type:<12}"
            f"${amount:<14.2f}"
            f"{category:<18}"
            f"{description[:23]:<25}"
            f"{date:<12}"
        )

    print("=" * 90)


def remove_transaction():
    view_transactions()

    try:
        transaction_id = int(
            input("\nEnter transaction ID to delete: ")
        )

        deleted = delete_transaction(transaction_id)

        if deleted:
            print("Transaction deleted successfully!")
        else:
            print("Transaction ID not found.")

    except ValueError:
        print("Please enter a valid transaction ID.")


def menu():
    while True:
        print_header()

        print("""
1. Add Income
2. Add Expense
3. View Transactions
4. Financial Summary
5. Category-wise Expense Report
6. Monthly Report
7. Expense Bar Chart
8. Income vs Expense Pie Chart
9. Delete Transaction
0. Exit
""")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_new_transaction("Income")

        elif choice == "2":
            add_new_transaction("Expense")

        elif choice == "3":
            view_transactions()

        elif choice == "4":
            show_summary()

        elif choice == "5":
            category_report()

        elif choice == "6":
            monthly_report()

        elif choice == "7":
            plot_expenses()

        elif choice == "8":
            plot_income_vs_expense()

        elif choice == "9":
            remove_transaction()

        elif choice == "0":
            print("\nThank you for using Personal Expense Tracker!")
            break

        else:
            print("\nInvalid choice. Please try again.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    create_table()
    menu()