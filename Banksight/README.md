# BankSight: Transaction Intelligence Dashboard

## Project Overview
BankSight is a banking analytics dashboard built using Python, SQL (SQLite), and Streamlit.
It analyzes customer behavior, transaction patterns, loans, branches, and detects potential fraud.

## Tech Stack
- Python
- SQLite (via sqlite3)
- Pandas
- Streamlit

## Features
- Interactive Streamlit dashboard
- 6 banking datasets integrated
- 15+ real-world SQL analytical queries
- Full CRUD operations
- Fraud detection using high-value transaction rules
- Credit/Debit balance simulation
- Filters by city, account type, transaction type, gender, date

## Datasets Used
- Customers
- Accounts
- Transactions
- Loans
- Branches
- Support Tickets

## How to Run the Project
1. Install dependencies  
   `pip install pandas streamlit`

2. Create database  
   `python create_db.py`

3. Insert data  
   `python insert_data.py`

4. Run Streamlit App  
   `streamlit run str_app.py`

## Project Outcome
The project helps banks:
- Profile customer behavior
- Detect fraud patterns
- Evaluate branch performance
- Improve customer support efficiency

## Created By
S K Eshwar
