
import streamlit as st
import plotly.express as px
import sqlite3

from sql_engine import generate_sql, run_sql_query
from data_manager import upload_dataset
from database import DB_PATH

st.set_page_config(
    page_title="AI SQL Business Analyst",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI-Powered SQL Business Analyst")

st.write(
    "Upload your business data and ask questions "
    "in plain English."
)

# --------------------------------
# SECTION 1: DATA UPLOAD
# --------------------------------

st.header("1. Upload Your Dataset")

uploaded_file = st.file_uploader(
    "Choose a CSV or Excel file",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    if st.button("Upload Dataset", type="primary"):

        try:
            with st.spinner("Importing your dataset..."):

                df, table_name = upload_dataset(uploaded_file)

            st.success(
                f"Dataset uploaded successfully! SQLite table: {table_name}"
            )

            st.write("Dataset Preview:")
            st.dataframe(df.head(10), use_container_width=True)

        except Exception as e:
            st.error(f"Upload failed: {e}")


# --------------------------------
# SECTION 2: AVAILABLE TABLES
# --------------------------------

st.header("2. Available Database Tables")

connection = sqlite3.connect(DB_PATH)

tables = connection.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""").fetchall()

connection.close()

for table in tables:
    st.write(f"📁 {table[0]}")


# --------------------------------
# SECTION 3: AI BUSINESS ANALYSIS
# --------------------------------

st.header("3. Ask Your Business Question")

st.write(
    "Example: What are the top 5 products based on total sales revenue?"
)

question = st.text_area(
    "Enter your business question:",
    placeholder="Example: What is the total revenue?"
)

if st.button("Analyze", type="primary"):

    if not question.strip():

        st.warning("Please enter a business question.")

    else:

        try:
            with st.spinner("Gemini is generating your SQL query..."):

                sql = generate_sql(question)

            st.subheader("Generated SQL")
            st.code(sql, language="sql")

            with st.spinner("Executing SQL query..."):

                result = run_sql_query(sql)

            st.subheader("Business Analysis")

            if result.empty:

                st.warning("No records found.")

            else:

                st.dataframe(
                    result,
                    use_container_width=True
                )

                if len(result.columns) >= 2:

                    first_column = result.columns[0]
                    second_column = result.columns[1]

                    if result[second_column].dtype.kind in "iuf":

                        fig = px.bar(
                            result,
                            x=first_column,
                            y=second_column,
                            title="Business Data Visualization"
                        )

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

                st.success("Analysis completed successfully!")

        except Exception as e:

            st.error(f"Something went wrong: {e}")
