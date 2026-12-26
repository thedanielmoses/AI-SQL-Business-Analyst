
import streamlit as st
from sql_engine import generate_sql, run_sql_query

question = "What are the top 5 products based on total sales revenue?"

print("Business Question:", question)

sql = generate_sql(question)

print("\nGenerated SQL:")
print(sql)

result = run_sql_query(sql)

print("\nQuery Results:")
print(result)
