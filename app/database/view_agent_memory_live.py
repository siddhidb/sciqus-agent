import sqlite3
import time
import os
import textwrap
from tabulate import tabulate

DB_PATH = "app/database/sciqus.db"
WRAP_WIDTH = 60
REFRESH_SECONDS = 3

def wrap(text):
    if not text:
        return ""
    return "\n".join(textwrap.wrap(text, WRAP_WIDTH))

def show():
    os.system("cls")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, agent_name, category, query, content, confidence, verified, created_at
    FROM agent_memory
    ORDER BY id DESC
    LIMIT 100
    """)

    rows = cursor.fetchall()

    rows = [
        (
            r[0],
            r[1],
            r[2],
            r[3],
            wrap(r[4]),
            r[5],
            "✅" if r[6] else "⚠️",
            r[7]
        )
        for r in rows
    ]

    headers = [
        "id", "agent", "category", "query",
        "content", "confidence", "verified", "created_at"
    ]

    print("🔴 LIVE AGENT MEMORY (ALL AGENTS)")
    print(tabulate(rows, headers=headers, tablefmt="grid"))

    conn.close()

while True:
    show()
    time.sleep(REFRESH_SECONDS)
