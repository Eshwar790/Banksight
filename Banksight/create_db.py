import sqlite3

conn = sqlite3.connect("banksight.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id TEXT PRIMARY KEY,
    name TEXT,
    gender TEXT,
    age INTEGER,
    city TEXT,
    account_type TEXT,
    join_date DATE
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    customer_id TEXT,
    account_balance REAL,
    last_updated TEXT,
    FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    txn_id TEXT PRIMARY KEY,
    customer_id TEXT,
    txn_type TEXT,
    amount REAL,
    txn_time TEXT,
    status TEXT,
    FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS loans (
    loan_id INTEGER PRIMARY KEY,
    customer_id TEXT,
    loan_type TEXT,
    loan_amount INTEGER,
    interest_rate REAL,
    loan_status TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS branches (
    branch_id INTEGER PRIMARY KEY,
    branch_name TEXT,
    city TEXT,
    manager_name TEXT,
    performance_rating INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS support_tickets (
    ticket_id TEXT PRIMARY KEY,
    customer_id TEXT,
    issue_category TEXT,
    date_opened DATE,
    date_closed DATE,
    priority TEXT,
    status TEXT,
    support_agent TEXT,
    customer_rating INTEGER
)
""")

conn.commit()
conn.close()

print("✅ Database and tables created successfully")
