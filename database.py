

import sqlite3

def get_connection():
    conn = sqlite3.connect("expenses.db")
    return conn


def create_table():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_type TEXT,
            category TEXT,
            amount REAL,
            description TEXT,
            date TEXT
        )
    """)

    conn.commit()
    conn.close()


create_table()
