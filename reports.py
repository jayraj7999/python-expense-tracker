import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB_NAME = "expense_tracker.db"


def load_dataframe():
    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query(
        "SELECT * FROM transactions",
        conn
    )

    conn.close()
    return df


def show_summary():
    df = load_dataframe()

    if df.empty:
        print("\nNo transactions available.")
        return

    income = df[
        df["transaction_type"] == "Income"
    ]["amount"].sum()

    expense = df[
        df["transaction_type"] == "Expense"
    ]["amount"].sum()

    balance = income - expense

    print("\n========== FINANCIAL SUMMARY ==========")
    print(f"Total Income : ${income:.2f}")
    print(f"Total Expense: ${expense:.2f}")
    print(f"Balance      : ${balance:.2f}")
    print("=======================================")


def category_report():
    df = load_dataframe()

    if df.empty:
        print("\nNo transactions available.")
        return

    expenses = df[
        df["transaction_type"] == "Expense"
    ]

    if expenses.empty:
        print("\nNo expense transactions available.")
        return

    report = (
        expenses.groupby("category")["amount"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n===== CATEGORY-WISE EXPENSES =====")
    print(report.to_string())
    print("==================================")


def monthly_report():
    df = load_dataframe()

    if df.empty:
        print("\nNo transactions available.")
        return

    df["date"] = pd.to_datetime(df["date"])
    df["month"] = df["date"].dt.to_period("M").astype(str)

    report = df.pivot_table(
        index="month",
        columns="transaction_type",
        values="amount",
        aggfunc="sum",
        fill_value=0
    )

    print("\n========== MONTHLY REPORT ==========")
    print(report.to_string())
    print("====================================")


def plot_expenses():
    df = load_dataframe()

    if df.empty:
        print("\nNo transactions available.")
        return

    expenses = df[
        df["transaction_type"] == "Expense"
    ]

    if expenses.empty:
        print("\nNo expenses available for chart.")
        return

    category_data = (
        expenses.groupby("category")["amount"]
        .sum()
        .sort_values(ascending=False)
    )

    category_data.plot(
        kind="bar",
        title="Expenses by Category"
    )

    plt.xlabel("Category")
    plt.ylabel("Amount ($)")
    plt.tight_layout()
    plt.show()


def plot_income_vs_expense():
    df = load_dataframe()

    if df.empty:
        print("\nNo transactions available.")
        return

    totals = (
        df.groupby("transaction_type")["amount"]
        .sum()
    )

    totals.plot(
        kind="pie",
        autopct="%1.1f%%",
        ylabel="",
        title="Income vs Expense"
    )

    plt.tight_layout()
    plt.show()