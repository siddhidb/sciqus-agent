import sqlite3
import json

DB_PATH = "raw.db"


def save_raw_data(company, tool_results):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS raw_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        data TEXT
    )
    """)

    cursor.execute(
        "INSERT INTO raw_data (company, data) VALUES (?, ?)",
        (company, json.dumps(tool_results))
    )

    conn.commit()
    conn.close()