import sqlite3
import os

DB_PATH = "kartify.db"  # adjust if your file is named/located differently

print("Looking for:", os.path.abspath(DB_PATH))
print("File exists:", os.path.exists(DB_PATH))

try:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("SELECT sqlite_version();")
    print("SQLite version:", cur.fetchone()[0])

    cur.execute("SELECT name FROM sqlite_master WHERE type='orders';")
    tables = [r[0] for r in cur.fetchall()]
    print("Tables:", tables)

    for t in tables:
        cur.execute(f"SELECT COUNT(*) FROM {t};")
        print(f"  {t}: {cur.fetchone()[0]} rows")

    conn.close()
    print("DB connection OK")
except sqlite3.Error as e:
    print("DB connection FAILED:", e)