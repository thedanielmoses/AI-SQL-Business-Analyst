
import sqlite3
import os
from pathlib import Path

# ---------------------------------------
# DATABASE LOCATION
# ---------------------------------------

# Use a temporary writable directory on Streamlit Cloud.
# Use the project database folder when running locally.

if Path("/mount/src").exists():
    DB_PATH = Path("/tmp/ai_sql_business_analyst/business.db")
else:
    DB_PATH = Path(__file__).parent / "database" / "business.db"


# ---------------------------------------
# CREATE DATABASE AND TABLES
# ---------------------------------------

def create_database():

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(str(DB_PATH))

    try:
        cursor = connection.cursor()

        # Create customers table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER PRIMARY KEY,
                customer_name TEXT NOT NULL,
                city TEXT,
                state TEXT
            )
        """)

        # Create products table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                product_id INTEGER PRIMARY KEY,
                product_name TEXT NOT NULL,
                category TEXT,
                price REAL
            )
        """)

        # Create sales table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                sale_id INTEGER PRIMARY KEY,
                customer_id INTEGER,
                product_id INTEGER,
                quantity INTEGER,
                sale_date TEXT,
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
                FOREIGN KEY (product_id) REFERENCES products(product_id)
            )
        """)

        # Sample customers
        cursor.executemany("""
            INSERT OR IGNORE INTO customers
            VALUES (?, ?, ?, ?)
        """, [
            (1, "Rahul Sharma", "Hyderabad", "Telangana"),
            (2, "Priya Reddy", "Vijayawada", "Andhra Pradesh"),
            (3, "Arjun Kumar", "Bengaluru", "Karnataka"),
            (4, "Sneha Rao", "Chennai", "Tamil Nadu"),
            (5, "Kiran Patel", "Mumbai", "Maharashtra")
        ])

        # Sample products
        cursor.executemany("""
            INSERT OR IGNORE INTO products
            VALUES (?, ?, ?, ?)
        """, [
            (1, "Laptop", "Electronics", 55000),
            (2, "Smartphone", "Electronics", 25000),
            (3, "Office Chair", "Furniture", 8000),
            (4, "Desk", "Furniture", 12000),
            (5, "Headphones", "Accessories", 2000)
        ])

        # Sample sales
        cursor.executemany("""
            INSERT OR IGNORE INTO sales
            VALUES (?, ?, ?, ?, ?)
        """, [
            (1, 1, 1, 2, "2026-01-05"),
            (2, 2, 2, 3, "2026-01-08"),
            (3, 3, 3, 4, "2026-01-12"),
            (4, 4, 4, 2, "2026-02-03"),
            (5, 5, 5, 5, "2026-02-10"),
            (6, 1, 2, 1, "2026-02-15"),
            (7, 2, 1, 1, "2026-03-01"),
            (8, 3, 5, 3, "2026-03-07"),
            (9, 4, 3, 2, "2026-03-12"),
            (10, 5, 4, 1, "2026-03-20")
        ])

        connection.commit()

        print("Business database initialized successfully!")

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# ---------------------------------------
# AUTOMATIC DATABASE INITIALIZATION
# ---------------------------------------

create_database()
