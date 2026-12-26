
import sqlite3
import re
import pandas as pd

from database import DB_PATH


def clean_table_name(filename):
    """Convert uploaded filename into a valid SQLite table name."""

    name = filename.rsplit(".", 1)[0].lower()
    name = re.sub(r"[^a-z0-9_]", "_", name)

    if not name or name[0].isdigit():
        name = "uploaded_" + name

    return name


def clean_column_names(columns):
    """Make column names SQLite-friendly."""

    cleaned = []

    for column in columns:
        name = str(column).strip().lower()
        name = re.sub(r"[^a-z0-9_]", "_", name)
        name = re.sub(r"_+", "_", name).strip("_")

        if not name:
            name = "unnamed_column"

        if name[0].isdigit():
            name = "column_" + name

        cleaned.append(name)

    # Make duplicate column names unique
    counts = {}
    unique_columns = []

    for name in cleaned:
        counts[name] = counts.get(name, 0) + 1

        if counts[name] > 1:
            name = f"{name}_{counts[name]}"

        unique_columns.append(name)

    return unique_columns


def upload_dataset(uploaded_file):
    """Read CSV or Excel and save it as a SQLite table."""

    filename = uploaded_file.name.lower()

    if filename.endswith(".csv"):
        df = pd.read_csv(uploaded_file)

    elif filename.endswith((".xlsx", ".xls")):
        df = pd.read_excel(uploaded_file)

    else:
        raise ValueError("Please upload a CSV or Excel file.")

    if df.empty:
        raise ValueError("The uploaded file contains no data.")

    if len(df.columns) == 0:
        raise ValueError("The uploaded file has no columns.")

    df.columns = clean_column_names(df.columns)

    table_name = "upload_" + clean_table_name(uploaded_file.name)
    connection = sqlite3.connect(DB_PATH)

    try:
        df.to_sql(
            table_name,
            connection,
            if_exists="replace",
            index=False
        )
    finally:
        connection.close()

    return df, table_name
