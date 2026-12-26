
import sqlite3
import pandas as pd
from database import DB_PATH

connection = sqlite3.connect(DB_PATH)

# Test 1: Display all customers
customers = pd.read_sql_query(
    "SELECT * FROM customers",
    connection
)

print("\nCUSTOMERS:")
print(customers)

# Test 2: Calculate total revenue
revenue = pd.read_sql_query("""
    SELECT SUM(s.quantity * p.price) AS total_revenue
    FROM sales s
    JOIN products p
    ON s.product_id = p.product_id
""", connection)

print("\nTOTAL REVENUE:")
print(revenue)

connection.close()
