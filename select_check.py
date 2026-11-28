import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kartify.db")

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row  # lets you access columns by name
cur = conn.cursor()

try:
    cur.execute("SELECT * FROM orders")
    rows = cur.fetchall()

    print("Columns:", [d[0] for d in cur.description])
    print("Row count:", len(rows))
    for row in rows:
        print(dict(row))
except sqlite3.OperationalError as e:
    print("Query failed:", e)
finally:
    conn.close()