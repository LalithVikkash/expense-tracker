import sqlite3
from datetime import datetime

# Connect to database (creates file if not exists)
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    description TEXT,
    date TEXT
)
""")
conn.commit()

# -------- Functions --------

def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food, Travel, etc.): ")
    description = input("Enter description: ")
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(
        "INSERT INTO expenses (amount, category, description, date) VALUES (?, ?, ?, ?)",
        (amount, category, description, date)
    )
    conn.commit()
    print("✅ Expense added successfully!\n")

def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    print("\n--- All Expenses ---")
    for row in rows:
        print(row)
    print()

def total_expenses():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    if total:
        print(f"\n💰 Total Expenses: {total}\n")
    else:
        print("\nNo expenses found.\n")

def delete_expense():
    expense_id = int(input("Enter expense ID to delete: "))
    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    print("🗑 Expense deleted successfully!\n")

# -------- Main Menu --------

while True:
    print("==== Expense Tracker ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Delete Expense")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        break
    else:
        print("Invalid choice!\n")

conn.close()