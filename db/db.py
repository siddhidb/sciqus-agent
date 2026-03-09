import sqlite3
from pathlib import Path

DB_PATH = Path("sciqus_signals.db")

def get_conn():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_conn()
    c = conn.cursor()

    # -----------------------------
    # External raw signals
    # -----------------------------
    c.execute("""
    CREATE TABLE IF NOT EXISTS external_signals_raw (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        tool TEXT,
        raw_json TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # -----------------------------
    # Internal raw signals
    # -----------------------------
    c.execute("""
    CREATE TABLE IF NOT EXISTS internal_signals_raw (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        account_id TEXT,
        raw_json TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()