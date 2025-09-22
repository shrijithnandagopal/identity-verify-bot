import sqlite3

conn = sqlite3.connect("data/customers.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
  id INTEGER PRIMARY KEY,
  name TEXT,
  dob TEXT,
  address TEXT,
  account_number TEXT,
  balance REAL
)
""")

cursor.executemany("INSERT OR IGNORE INTO customers VALUES (?, ?, ?, ?, ?, ?)", [
    (1, 'Alice Johnson', '1990-05-12', '123 King St', 'AC123', 4000.50),
    (2, 'Bob Smith', '1985-11-03', '456 Queen Rd', 'AC456', 2200.00)
])

conn.commit()
conn.close()
