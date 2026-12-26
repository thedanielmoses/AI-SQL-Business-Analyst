
import sqlite3
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from google import genai

from database import DB_PATH


# ---------------------------------------
# GEMINI CONFIGURATION
# ---------------------------------------

client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

MODEL_NAME = "gemini-3.5-flash-lite"


# ---------------------------------------
# DATABASE SCHEMA DETECTION
# ---------------------------------------

def get_database_schema():
    """Automatically detect all tables and columns in SQLite."""

    database_uri = Path(DB_PATH).resolve().as_uri() + "?mode=ro"

    connection = sqlite3.connect(
        database_uri,
        uri=True
    )

    try:
        tables = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
            ORDER BY name
        """).fetchall()

        schema = ""

        for (table_name,) in tables:

            safe_name = table_name.replace('"', '""')

            columns = connection.execute(
                f'PRAGMA table_info("{safe_name}")'
            ).fetchall()

            schema += f"\nTable: {table_name}\n"

            for column in columns:
                schema += (
                    f"- {column[1]} "
                    f"({column[2] or 'UNKNOWN'})\n"
                )

        return schema

    finally:
        connection.close()


# ---------------------------------------
# CLEAN GEMINI RESPONSE
# ---------------------------------------

def clean_sql_response(sql):
    """Remove Markdown formatting from Gemini's SQL response."""

    if not sql:
        raise ValueError("Gemini returned an empty response.")

    sql = sql.strip()

    sql = re.sub(
        r"^```(?:sql)?\s*",
        "",
        sql,
        flags=re.IGNORECASE
    )

    sql = re.sub(
        r"\s*```$",
        "",
        sql
    )

    return sql.strip()


# ---------------------------------------
# GENERATE SQL USING GEMINI
# ---------------------------------------

def generate_sql(question):
    """Convert a natural-language business question into SQLite SQL."""

    if not question or not question.strip():
        raise ValueError("Please enter a business question.")

    schema = get_database_schema()

    if not schema.strip():
        raise ValueError("No database tables were found.")

    prompt = f"""
You are an expert SQLite Business Analyst.

DATABASE SCHEMA:
{schema}

USER QUESTION:
{question}

YOUR TASK:
Convert the user's question into one valid SQLite SELECT query.

STRICT RULES:
1. Use only tables listed in the database schema.
2. Use only columns listed in the database schema.
3. Identify the most relevant table for the question.
4. Use correct SQL functions such as SUM, AVG, COUNT and MAX.
5. Use JOIN only when necessary.
6. For average salary questions, use AVG(salary).
7. Return exactly one SQL SELECT query.
8. Never return SELECT NULL.
9. Never generate INSERT, UPDATE, DELETE, DROP, ALTER or CREATE.
10. Do not include Markdown formatting.
11. Do not include explanations.
12. If the question cannot be answered using the schema,
    return an appropriate error message beginning with ERROR:.

EXAMPLES:

Question: What is the average salary of employees in upload_employee_data?

SQL:
SELECT AVG(salary) AS average_salary
FROM upload_employee_data;

Question: What is the total revenue?

SQL:
SELECT SUM(quantity * price) AS total_revenue
FROM sales
JOIN products USING (product_id);

RETURN ONLY THE SQL QUERY.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    sql = clean_sql_response(response.text)

    if sql.upper().startswith("ERROR:"):
        raise ValueError(sql)

    if not re.match(r"^SELECT\b", sql, re.IGNORECASE):
        raise ValueError(
            "Gemini did not generate a valid SELECT query. "
            "Please try rephrasing your question."
        )

    if sql.upper() == "SELECT NULL;":
        raise ValueError(
            "Gemini generated an empty SQL result. "
            "Please try another question."
        )

    return sql


# ---------------------------------------
# VALIDATE SQL QUERY
# ---------------------------------------

def validate_sql(sql):
    """Allow only a single read-only SELECT query."""

    if not sql or not sql.strip():
        raise ValueError("SQL query cannot be empty.")

    cleaned_sql = sql.strip()

    # Remove one optional trailing semicolon
    if cleaned_sql.endswith(";"):
        cleaned_sql = cleaned_sql[:-1].strip()

    # Only SELECT statements are allowed
    if not re.match(
        r"^SELECT\b",
        cleaned_sql,
        re.IGNORECASE
    ):
        raise ValueError("Only SELECT queries are allowed.")

    # Reject multiple statements and SQL comments
    if ";" in cleaned_sql:
        raise ValueError("Multiple SQL statements are not allowed.")

    if "--" in cleaned_sql or "/*" in cleaned_sql:
        raise ValueError("SQL comments are not allowed.")

    return cleaned_sql


# ---------------------------------------
# EXECUTE SQL QUERY
# ---------------------------------------

def run_sql_query(sql):
    """Execute a validated SQL query in read-only mode."""

    cleaned_sql = validate_sql(sql)

    database_uri = Path(DB_PATH).resolve().as_uri() + "?mode=ro"

    connection = sqlite3.connect(
        database_uri,
        uri=True
    )

    try:
        connection.execute("PRAGMA query_only = ON")

        result = pd.read_sql_query(
            cleaned_sql,
            connection
        )

        return result

    finally:
        connection.close()
