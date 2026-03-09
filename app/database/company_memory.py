import sqlite3
import json
from datetime import datetime, timedelta
from typing import Optional, Dict

DB_PATH = "company_memory.db"


# -------------------------------
# CONNECTION
# -------------------------------
def get_connection():
    return sqlite3.connect(DB_PATH)


# -------------------------------
# INIT TABLE
# -------------------------------
def init_company_memory():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS company_memory (
        company TEXT PRIMARY KEY,
        google_data TEXT,
        jobs_data TEXT,
        news_data TEXT,
        glassdoor_data TEXT,
        last_updated TEXT
    )
    """)

    conn.commit()
    conn.close()


# -------------------------------
# SAVE MEMORY
# -------------------------------
def save_company_memory(
    company: str,
    google_data: Optional[Dict],
    jobs_data: Optional[Dict],
    news_data: Optional[Dict],
    glassdoor_data: Optional[Dict],
):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    INSERT OR REPLACE INTO company_memory
    (company, google_data, jobs_data, news_data, glassdoor_data, last_updated)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        company,
        json.dumps(google_data) if google_data else None,
        json.dumps(jobs_data) if jobs_data else None,
        json.dumps(news_data) if news_data else None,
        json.dumps(glassdoor_data) if glassdoor_data else None,
        datetime.utcnow().isoformat()
    ))

    conn.commit()
    conn.close()


# -------------------------------
# LOAD MEMORY
# -------------------------------
def load_company_memory(company: str) -> Optional[Dict]:
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT google_data, jobs_data, news_data, glassdoor_data, last_updated
    FROM company_memory
    WHERE company = ?
    """, (company,))

    row = cur.fetchone()
    conn.close()

    if not row:
        return None

    return {
        "google": json.loads(row[0]) if row[0] else None,
        "jobs": json.loads(row[1]) if row[1] else None,
        "news": json.loads(row[2]) if row[2] else None,
        "glassdoor": json.loads(row[3]) if row[3] else None,
        "last_updated": row[4]
    }


# -------------------------------
# MEMORY FRESHNESS CHECK
# -------------------------------
def is_memory_stale(last_updated: str, days: int = 7) -> bool:
    """
    Returns True if memory is older than N days
    """
    try:
        return (
            datetime.utcnow()
            - datetime.fromisoformat(last_updated)
        ) > timedelta(days=days)
    except Exception:
        return True

def save_normalized_signals(company: str, signals: Dict):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS company_signals (
        company TEXT,
        signals TEXT,
        created_at TEXT
    )
    """)

    cur.execute("""
    INSERT INTO company_signals (company, signals, created_at)
    VALUES (?, ?, ?)
    """, (
        company,
        json.dumps(signals),
        datetime.utcnow().isoformat()
    ))

    conn.commit()
    conn.close()