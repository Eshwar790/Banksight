import streamlit as st
import sqlite3
import pandas as pd

# Database connection
conn = sqlite3.connect("banksight.db", check_same_thread=False)

st.set_page_config(page_title="BankSight Dashboard", layout="wide")
st.title("🏦 BankSight: Transaction Intelligence Dashboard")

menu = st.sidebar.selectbox(
    "Navigation",
    ["🏠 Introduction", "📊 View Tables", "🧠 Analytical Insights", "✏️ CRUD Operations"]
)

# =========================
# INTRODUCTION
# =========================
if menu == "🏠 Introduction":
    st.write("""
    **BankSight** is a Transaction Intelligence Dashboard that helps banks
    analyze customers, accounts, transactions, loans, and detect
    suspicious transaction patterns using **SQL, Python, and Streamlit**.
    """)

# =========================
# VIEW TABLES
# =========================
elif menu == "📊 View Tables":
    table = st.selectbox(
        "Select Table",
        ["customers", "accounts", "transactions", "loans", "branches", "support_tickets"]
    )
    df = pd.read_sql(f"SELECT * FROM {table}", conn)
    st.dataframe(df)

# =========================
# ANALYTICAL INSIGHTS
# =========================
elif menu == "🧠 Analytical Insights":
    query_option = st.selectbox(
        "Select Question",
        [
            "Transaction Volume by Type",
            "Suspicious Transactions",
            "High Value Transactions"
        ]
    )

    # 1. Transaction Volume by Type
    if query_option == "Transaction Volume by Type":
        q = """
        SELECT 
            transaction_type,
            SUM(amount) AS total_amount
        FROM transactions
        GROUP BY transaction_type
        """

    # 2. Suspicious / Failed Transactions (derived logic)
    elif query_option == "Suspicious Transactions":
        q = """
        SELECT 
            transaction_type,
            COUNT(*) AS suspicious_count
        FROM transactions
        WHERE amount < 0
        GROUP BY transaction_type
        """

    # 3. High Value Transactions (Fraud Indicator)
    else:
        q = """
        SELECT 
            a.customer_id,
            COUNT(*) AS high_value_txn_count
        FROM transactions t
        JOIN accounts a 
            ON t.account_id = a.account_id
        WHERE t.amount > 20000
        GROUP BY a.customer_id
        HAVING COUNT(*) >= 2
        """

    st.dataframe(pd.read_sql(q, conn))

# =========================
# CRUD OPERATIONS
# =========================
elif menu == "✏️ CRUD Operations":
    st.subheader("➕ Add Customer")

    customer_id = st.text_input("Customer ID")
    customer_name = st.text_input("Customer Name")
    age = st.number_input("Age", min_value=18, max_value=100)
    gender = st.selectbox("Gender", ["Male", "Female"])
    city = st.text_input("City")
    open_date = st.date_input("Account Open Date")

    if st.button("Insert Customer"):
        conn.execute(
            """
            INSERT INTO customers
            (customer_id, customer_name, age, gender, city, account_open_date)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (customer_id, customer_name, age, gender, city, open_date)
        )
        conn.commit()
        st.success("✅ Customer Added Successfully")
