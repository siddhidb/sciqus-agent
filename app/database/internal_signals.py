import sqlite3
import json

DB_PATH = "sciqus.db"


# ✅ create table
def init_internal_signal_table():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS internal_signals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        signals TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


# ✅ save signals
def save_internal_signals(company, signals: dict):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO internal_signals (company, signals) VALUES (?, ?)",
        (company, json.dumps(signals))
    )

    conn.commit()
    conn.close()


# ✅ get signals
def get_internal_signals(company):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute(
        "SELECT signals FROM internal_signals WHERE company=? ORDER BY id DESC LIMIT 1",
        (company,)
    )

    row = cur.fetchone()
    conn.close()

    if row:
        return json.loads(row[0])
    return {}