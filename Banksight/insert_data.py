import pandas as pd
import sqlite3

conn = sqlite3.connect("banksight.db")

pd.read_csv("data/customers.csv").to_sql("customers", conn, if_exists="replace", index=False)
pd.read_csv("data/accounts.csv").to_sql("accounts", conn, if_exists="replace", index=False)
pd.read_csv("data/transactions.csv").to_sql("transactions", conn, if_exists="replace", index=False)
pd.read_csv("data/loans.csv").to_sql("loans", conn, if_exists="replace", index=False)
pd.read_csv("data/branches.csv").to_sql("branches", conn, if_exists="replace", index=False)
pd.read_csv("data/support_tickets.csv").to_sql("support_tickets", conn, if_exists="replace", index=False)

conn.close()
print("✅ All data inserted successfully")
