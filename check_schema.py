
from sql_engine import get_database_schema

print("DATABASE SCHEMA")
print("================")

schema = get_database_schema()

print(schema)

if "upload_employee_data" in schema:
    print("\nSUCCESS: Employee table found!")
else:
    print("\nERROR: Employee table not found!")
