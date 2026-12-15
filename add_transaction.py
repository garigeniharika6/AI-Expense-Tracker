
import streamlit as st
from database import get_connection

st.title("➕ Add Transaction")

transaction_type = st.selectbox(
    "Transaction Type",
    ["Income", "Expense"]
)

category = st.selectbox(
    "Category",
    [
        "Food",
        "Shopping",
        "Travel",
        "Education",
        "Bills",
        "Salary",
        "Freelance",
        "Other"
    ]
)

amount = st.number_input(
    "Amount (₹)",
    min_value=0.0,
    step=100.0
)

description = st.text_input("Description")

date = st.date_input("Transaction Date")

if st.button("Save Transaction"):

    if amount > 0:

        conn = get_connection()

        conn.execute("""
            INSERT INTO transactions
            (transaction_type, category, amount, description, date)
            VALUES (?, ?, ?, ?, ?)
        """, (
            transaction_type,
            category,
            amount,
            description,
            str(date)
        ))

        conn.commit()
        conn.close()

        st.success("Transaction added successfully!")

    else:
        st.error("Please enter an amount greater than zero.")
