import sqlite3
import time
import os
import textwrap
from tabulate import tabulate

DB_PATH = "app/database/sciqus.db"
TABLE = "research_results"
WRAP_WIDTH = 60
REFRESH_SECONDS = 5

def wrap(text):
    if not text:
        return ""
    return "\n".join(textwrap.wrap(text, WRAP_WIDTH))

def show_table():
    os.system("cls")  # Windows clear screen

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(f"SELECT id, query, summary, created_at FROM {TABLE} ORDER BY id DESC")
    rows = cursor.fetchall()

    rows = [
        (r[0], r[1], wrap(r[2]), r[3])
        for r in rows
    ]

    headers = ["id", "query", "summary", "created_at"]

    print("🔴 LIVE DATABASE VIEW (auto refresh)")
    print(tabulate(rows, headers=headers, tablefmt="grid"))

    conn.close()

while True:
    show_table()
    time.sleep(REFRESH_SECONDS)
