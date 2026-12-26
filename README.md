# 📊 AI-Powered SQL Business Analyst

An AI-powered business analytics application that converts natural-language questions into SQL queries using Google Gemini. Upload business datasets, analyze them using SQLite, and visualize results through an interactive Streamlit dashboard.

## 🚀 Live Demo

[Open Live Application](YOUR_STREAMLIT_CLOUD_APP_URL)

## 📌 Project Overview

The AI-Powered SQL Business Analyst helps users analyze business data without manually writing SQL queries.

Users can upload CSV or Excel datasets and ask questions in plain English. Google Gemini converts those questions into SQL queries, which are executed against an SQLite database. The results are displayed in an interactive dashboard with data visualizations.

## ✨ Features

- **Dataset Upload:** Upload CSV and Excel files.
- **Automatic Database Storage:** Store uploaded datasets in SQLite.
- **AI SQL Generation:** Convert natural-language questions into SQL using Google Gemini.
- **SQL Execution:** Execute read-only SELECT queries.
- **Data Preview:** Preview uploaded datasets.
- **Business Analysis:** Display query results in tabular format.
- **Data Visualization:** Generate interactive charts using Plotly.
- **Dynamic Schema Detection:** Detect available database tables and columns.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Google Gemini API | AI-powered SQL generation |
| SQLite | Database management |
| Pandas | Data processing |
| Plotly | Data visualization |
| OpenPyXL | Excel file handling |

## 📂 Project Structure

```text
AI-SQL-Business-Analyst/
│
├── app.py
├── database.py
├── data_manager.py
├── sql_engine.py
├── requirements.txt
├── .gitignore
│
├── database/
│   └── business.db
│
└── .streamlit/
    └── secrets.toml
```

The database and secrets files are generated or configured locally and are excluded from GitHub.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/thedanielmoses/AI-SQL-Business-Analyst.git
```

### 2. Navigate to the project

```bash
cd AI-SQL-Business-Analyst
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a file named `secrets.toml` inside the `.streamlit` folder.

Add:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Get an API key from [Google AI Studio](https://aistudio.google.com/).

Never publish your actual API key on GitHub.

### 7. Run the application

```bash
python -m streamlit run app.py
```

## 💡 Example Business Questions

- What is the average salary of employees?
- Which department has the highest average salary?
- What is the total revenue?
- Which products generate the highest revenue?
- What are the top five products based on sales?

## 📊 Example Analysis

For the sample employee dataset:

| Employee | Department | Salary |
|---|---|---:|
| Rahul | IT | ₹40,000 |
| Priya | HR | ₹35,000 |
| Arjun | Sales | ₹45,000 |
| Sneha | IT | ₹50,000 |
| Kiran | Finance | ₹42,000 |

**Average salary: ₹42,400**

## 🔐 Security

- API credentials are stored using Streamlit secrets.
- Sensitive configuration files are excluded from Git.
- SQL execution is restricted to SELECT queries by the application.

This is an educational portfolio project, not a production-hardened database security system.

## 👨‍💻 Developer

**Daniel Moses Godi**

- GitHub: [@thedanielmoses](https://github.com/thedanielmoses)

## 🎯 Project Objective

To demonstrate the practical integration of Artificial Intelligence, SQL databases, Python data processing, and interactive business analytics in a single application.