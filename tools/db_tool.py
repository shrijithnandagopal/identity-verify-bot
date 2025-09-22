import sqlite3

def lookup_customer(dob, address):
    conn = sqlite3.connect("data/customers.db")
    cursor = conn.cursor()
    query = "SELECT * FROM customers WHERE dob = ? AND address = ?"
    cursor.execute(query, (dob, address))
    result = cursor.fetchone()
    conn.close()
    return result
