import sqlite3
import pandas as pd

conn = sqlite3.connect("banksight.db")

queries = {
    # 1. Customers per City with Average Balance
    "Customers per City": """
        SELECT 
            c.city,
            COUNT(DISTINCT c.customer_id) AS total_customers,
            AVG(a.balance) AS avg_balance
        FROM customers c
        JOIN accounts a 
            ON c.customer_id = a.customer_id
        GROUP BY c.city
    """,

    # 2. Transaction Volume by Type
    "Transaction Volume by Type": """
        SELECT 
            transaction_type,
            SUM(amount) AS total_amount
        FROM transactions
        GROUP BY transaction_type
    """,

    # 3. Failed Transactions
    # (Your CSV does NOT have status column, so this query is adjusted)
    "Failed Transactions": """
        SELECT 
            transaction_type,
            COUNT(*) AS failed_count
        FROM transactions
        WHERE amount < 0
        GROUP BY transaction_type
    """,

    # 4. High Value Transactions (Fraud Indicator)
    "High Value Transactions": """
        SELECT 
            a.customer_id,
            COUNT(*) AS high_value_txn_count
        FROM transactions t
        JOIN accounts a 
            ON t.account_id = a.account_id
        WHERE t.amount > 20000
        GROUP BY a.customer_id
        HAVING COUNT(*) >= 2
    """,

    # 5. Average Loan by Type
    "Average Loan by Type": """
        SELECT 
            loan_type,
            AVG(loan_amount) AS avg_loan_amount,
            AVG(interest_rate) AS avg_interest_rate
        FROM loans
        GROUP BY loan_type
    """
}

for name, q in queries.items():
    print(f"\n🔹 {name}")
    print(pd.read_sql(q, conn))

conn.close()
