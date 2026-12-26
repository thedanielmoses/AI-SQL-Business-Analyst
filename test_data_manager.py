
import sqlite3
from io import BytesIO

from database import DB_PATH
from data_manager import upload_dataset

# Create a sample CSV file for testing
sample_file = BytesIO(
    b"Product,Revenue\n"
    b"Laptop,165000\n"
    b"Smartphone,100000\n"
    b"Headphones,16000\n"
)

sample_file.name = "test_sales.csv"

# Upload CSV into SQLite
df, table_name = upload_dataset(sample_file)

print("Upload successful!")
print("Table name:", table_name)
print("\nUploaded data:")
print(df)

# Verify data inside SQLite
connection = sqlite3.connect(DB_PATH)

result = connection.execute(
    f"SELECT * FROM {table_name}"
).fetchall()

print("\nSQLite records:")
print(result)

connection.close()

