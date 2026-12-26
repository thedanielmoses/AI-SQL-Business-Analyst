from sql_engine import generate_sql, run_sql_query

question = "What is the average salary of employees in upload_employee_data?"

print("Question:", question)

sql = generate_sql(question)

print("\nGenerated SQL:")
print(sql)

result = run_sql_query(sql)

print("\nResult:")
print(result)