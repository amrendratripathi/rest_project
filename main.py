import sqlite3
from datetime import datetime

# Database connection
def connect_db():
    return sqlite3.connect('restaurant.db')

# Create tables if not exist
def create_tables():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS menu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            total REAL,
            date TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bill_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bill_id INTEGER,
            item_id INTEGER,
            quantity INTEGER,
            FOREIGN KEY (bill_id) REFERENCES bills(id),
            FOREIGN KEY (item_id) REFERENCES menu(id)
        )
    """)
    db.commit()
    cursor.close()
    db.close()

# Add menu item
def add_menu_item(name, price):
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("INSERT INTO menu (name, price) VALUES (?, ?)", (name, price))
    db.commit()
    cursor.close()
    db.close()
    print("Menu item added successfully!")

# View menu
def view_menu():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM menu")
    items = cursor.fetchall()
    if items:
        print("Menu:")
        for item in items:
            print(f"{item[0]}. {item[1]} - Rs.{item[2]}")
    else:
        print("No items in menu.")
    cursor.close()
    db.close()

# Delete all menu items
def delete_all_menu():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM menu")
    db.commit()
    cursor.close()
    db.close()
    print("All menu items deleted successfully!")

# Take order
def take_order():
    customer_name = input("Enter customer name: ")
    items = []
    total = 0
    while True:
        view_menu()
        item_id = int(input("Enter item ID to add (0 to finish): "))
        if item_id == 0:
            break
        quantity = int(input("Enter quantity: "))
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("SELECT name, price FROM menu WHERE id = ?", (item_id,))
        item = cursor.fetchone()
        if item:
            items.append((item_id, quantity))
            total += item[1] * quantity
        else:
            print("Invalid item ID.")
        cursor.close()
        db.close()
    if items:
        # Insert bill
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("INSERT INTO bills (customer_name, total) VALUES (?, ?)", (customer_name, total))
        bill_id = cursor.lastrowid
        # Insert items
        for item_id, qty in items:
            cursor.execute("INSERT INTO bill_items (bill_id, item_id, quantity) VALUES (?, ?, ?)", (bill_id, item_id, qty))
        db.commit()
        cursor.close()
        db.close()
        print(f"Bill generated for {customer_name}. Total: Rs.{total}")
    else:
        print("No items ordered.")

# View bills
def view_bills():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM bills")
    bills = cursor.fetchall()
    if bills:
        print("Bills:")
        for bill in bills:
            print(f"ID: {bill[0]}, Customer: {bill[1]}, Total: Rs.{bill[2]}, Date: {bill[3]}")
    else:
        print("No bills found.")
    cursor.close()
    db.close()

# Main menu
def main():
    create_tables()
    while True:
        print("\nRestaurant Billing Management System")
        print("1. Add Menu Item")
        print("2. View Menu")
        print("3. Take Order")
        print("4. View Bills")
        print("5. Delete All Menu Items")
        print("6. Exit")
        choice = input("Enter choice: ")
        if choice == '1':
            name = input("Enter item name: ")
            price = float(input("Enter price: "))
            add_menu_item(name, price)
        elif choice == '2':
            view_menu()
        elif choice == '3':
            take_order()
        elif choice == '4':
            view_bills()
        elif choice == '5':
            delete_all_menu()
        elif choice == '6':
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()