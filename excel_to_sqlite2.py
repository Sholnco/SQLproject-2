import sqlite3
import pandas as pd

# Load Excel file
xls = pd.ExcelFile("Advanced SQL Queries Assignment 2.xlsx")

# -------------------- Load Orders --------------------
orders = pd.read_excel(xls, sheet_name="Sheet1", skiprows=2, nrows=5)
orders.columns = ["OrderID", "CustomerName", "OrderDate", "Product", "Quantity", "Price", "State"]

# -------------------- Load Payments --------------------
# Take only first 5 columns (A:E)
payments = pd.read_excel(xls, sheet_name="Sheet1", skiprows=11, usecols="A:E")
payments.columns = ["PaymentID", "OrderID", "PaymentDate", "PaymentAmount", "PaymentMethod"]

# -------------------- Save both to SQLite --------------------
conn = sqlite3.connect("assignment2.db")
orders.to_sql("Orders", conn, if_exists="replace", index=False)
payments.to_sql("Payments", conn, if_exists="replace", index=False)
conn.close()

print("✅ Orders and Payments imported successfully")

# -------------------- Verify import --------------------
conn = sqlite3.connect("assignment2.db")
cursor = conn.cursor()

print("\n📂 Tables in DB:")
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print(cursor.fetchall())

print("\n👤 Orders Sample:")
cursor.execute("SELECT * FROM Orders LIMIT 5;")
print(cursor.fetchall())

print("\n💳 Payments Sample:")
cursor.execute("SELECT * FROM Payments LIMIT 5;")
print(cursor.fetchall())

conn.close()
