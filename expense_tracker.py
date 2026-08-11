import sqlite3

connection = sqlite3.connect("expenses.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        item TEXT,
        company TEXT,
        price REAL,
        date TEXT
    )
""")

connection.commit()

def add_expense():

    item = input("Item: ")
    company = input("Company: ")
    while True:
        try:
            price = float(input("price: "))
            break
        except ValueError:
            print("Please enter a number")
    date = input("date: ")

    cursor.execute(
        "INSERT INTO expenses (item, company, price, date) VALUES (?, ?, ?, ?)",
        (item, company, price, date)
    )

    connection.commit()

def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    for row in rows:
        item, company, price, date = row
        print(f"Item: {item}  company: {company}  price: ${price}  date: {date}")
        print()

def total_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    total = 0

    for row in rows:
        total += row[2]
    print(f"Total: ${total:.2f}")
    print()

while True:
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")
    print("-----------------")
    print()
    choice = input("Choice: ")
    print()

    if choice == "1":
        print("Add Expense")
        print("-----------")
        add_expense()

    elif choice == "2":
        view_expenses()
        print("------------------------------------")

    elif choice == "3":
        total_expenses()
        print("------------------")

    elif choice == "4":
        break

    else:
        print("Invalid choice")
        print()

connection.close()


