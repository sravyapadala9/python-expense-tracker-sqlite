import sqlite3

conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item TEXT,
    amount REAL
)
""")

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter Expense Name: ")
        amount = float(input("Enter Amount: ₹"))

        cursor.execute(
            "INSERT INTO expenses(item, amount) VALUES(?, ?)",
            (item, amount)
        )
        conn.commit()

        print("Expense Added Successfully!")

    elif choice == "2":
        cursor.execute("SELECT * FROM expenses")
        records = cursor.fetchall()

        if not records:
            print("No Expenses Found.")
        else:
            print("\nExpense Records")
            for record in records:
                print(f"ID: {record[0]}")
                print(f"Item: {record[1]}")
                print(f"Amount: ₹{record[2]}")
                print("---------------------")

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

conn.close()