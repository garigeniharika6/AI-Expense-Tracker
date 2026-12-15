
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from database import get_connection

st.set_page_config(
    page_title="AI Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# Dashboard title
st.title("💰 AI Expense Tracker")
st.write("Manage your income, expenses and savings.")
# Load transactions
conn = get_connection()

df = pd.read_sql_query(
    "SELECT * FROM transactions",
    conn
)

conn.close()

# Calculate financial information
income = df[df["transaction_type"] == "Income"]["amount"].sum()

expenses = df[df["transaction_type"] == "Expense"]["amount"].sum()

balance = income - expenses

# Dashboard metrics
st.subheader("Financial Overview")

c1, c2, c3 = st.columns(3)

c1.metric("Total Income", f"₹{income:,.2f}")
c2.metric("Total Expenses", f"₹{expenses:,.2f}")
c3.metric("Available Balance", f"₹{balance:,.2f}")

st.divider()

# Expense category chart
st.subheader("Category-wise Expenses")

expense_df = df[df["transaction_type"] == "Expense"]

if not expense_df.empty:

    category_data = expense_df.groupby("category")["amount"].sum()

    fig, ax = plt.subplots()

    category_data.plot(
        kind="pie",
        autopct="%1.1f%%",
        ax=ax
    )

    ax.set_ylabel("")
    st.pyplot(fig)

else:
    st.info("No expense records available yet.")

# Transaction history
st.subheader("Recent Transactions")

st.dataframe(
    df.sort_values("date", ascending=False),
    use_container_width=True
)
