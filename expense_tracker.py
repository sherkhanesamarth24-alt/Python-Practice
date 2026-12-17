
import pandas as pd
import matplotlib.pyplot as plt
import os

FILE = "expenses.csv"

def load_expenses():
    if os.path.exists(FILE):
        return pd.read_csv(FILE)

    return pd.DataFrame(
        columns=["Category", "Amount", "Description"]
    )


def add_expense(df):
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    new_expense = pd.DataFrame([{
        "Category": category,
        "Amount": amount,
        "Description": description
    }])

    df = pd.concat(
        [df, new_expense],
        ignore_index=True
    )

    df.to_csv(FILE, index=False)

    print("Expense added successfully!")
    return df


def show_expenses(df):
    if df.empty:
        print("No expenses recorded.")
    else:
        print("\nExpense Records:")
        print(df.to_string(index=False))


def show_summary(df):
    if df.empty:
        print("No data available.")
        return

    total = df["Amount"].sum()

    print("\nTotal Expenses:", round(total, 2))

    print("\nCategory-wise Spending:")
    print(
        df.groupby("Category")["Amount"].sum()
    )


def show_chart(df):
    if df.empty:
        print("No data available.")
        return

    category_totals = df.groupby(
        "Category"
    )["Amount"].sum()

    category_totals.plot(
        kind="bar",
        title="Expense Analysis",
        xlabel="Category",
        ylabel="Amount"
    )

    plt.tight_layout()
    plt.show()


def main():
    df = load_expenses()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Summary")
        print("4. Show Expense Chart")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            try:
                df = add_expense(df)
            except ValueError:
                print("Please enter a valid amount.")

        elif choice == "2":
            show_expenses(df)

        elif choice == "3":
            show_summary(df)

        elif choice == "4":
            show_chart(df)

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()

