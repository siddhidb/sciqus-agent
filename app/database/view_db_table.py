# # scripts/view_db_table.py

# import sqlite3
# from tabulate import tabulate

# DB_PATH = "app/database/sciqus.db"
# TABLE_NAME = "research_results"

# def show_table():
#     conn = sqlite3.connect(DB_PATH)
#     cursor = conn.cursor()

#     # Fetch data
#     cursor.execute(f"SELECT * FROM {TABLE_NAME};")
#     rows = cursor.fetchall()

#     # Fetch column names
#     cursor.execute(f"PRAGMA table_info({TABLE_NAME});")
#     headers = [col[1] for col in cursor.fetchall()]

#     if not rows:
#         print("⚠️ No data found in table.")
#     else:
#         print(tabulate(rows, headers=headers, tablefmt="grid"))

#     conn.close()

# if __name__ == "__main__":
#     show_table()
# app/database/view_db_table.py

import sqlite3
from tabulate import tabulate
import textwrap

DB_PATH = "app/database/sciqus.db"
TABLE = "research_results"

WRAP_WIDTH = 60  # adjust if needed

def wrap(text):
    if not text:
        return ""
    return "\n".join(textwrap.wrap(text, WRAP_WIDTH))

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute(f"SELECT id, query, summary, created_at FROM {TABLE}")
rows = cursor.fetchall()

# wrap summary column (index 2)
rows = [
    (r[0], r[1], wrap(r[2]), r[3])
    for r in rows
]

headers = ["id", "query", "summary", "created_at"]

print(tabulate(rows, headers=headers, tablefmt="grid"))

conn.close()
