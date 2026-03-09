
# import sqlite3
# from datetime import datetime
# from pathlib import Path

# # Always resolve DB relative to this file
# BASE_DIR = Path(__file__).resolve().parent
# DB_NAME = BASE_DIR / "sciqus.db"


# def init_db():
#     conn = sqlite3.connect(DB_NAME)
#     cursor = conn.cursor()

#     # 🔹 Unified agent memory (single source of truth)
#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS agent_memory (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         agent_name TEXT,
#         category TEXT,
#         query TEXT,
#         content TEXT,
#         confidence REAL,
#         verified INTEGER,
#         created_at TEXT
#     )
#     """)

#     conn.commit()
#     conn.close()


# def save_agent_memory(
#     agent_name: str,
#     category: str,
#     query: str,
#     content: str,
#     confidence: float | None = None,
#     verified: int = 0
# ):
#     conn = sqlite3.connect(DB_NAME)
#     cursor = conn.cursor()

#     cursor.execute("""
#     INSERT INTO agent_memory
#     (agent_name, category, query, content, confidence, verified, created_at)
#     VALUES (?, ?, ?, ?, ?, ?, ?)
#     """, (
#         agent_name,
#         category,
#         query,
#         content,
#         confidence,
#         verified,
#         datetime.now().isoformat()
#     ))

#     conn.commit()
#     conn.close()
import sqlite3
from datetime import datetime
from pathlib import Path
import json

# ==========================================================
# DB PATH
# ==========================================================
BASE_DIR = Path(__file__).resolve().parent
DB_NAME = BASE_DIR / "sciqus.db"


def get_conn():
    return sqlite3.connect(DB_NAME)


# ==========================================================
# INIT DB
# ==========================================================
def init_db():
    conn = get_conn()
    cur = conn.cursor()

    # ---------------- Agent Memory ----------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS agent_memory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        agent_name TEXT,
        category TEXT,
        query TEXT,
        content TEXT,
        confidence REAL,
        verified INTEGER,
        created_at TEXT
    )
    """)

    # ---------------- External Signals ----------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS external_signals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        raw_data TEXT,
        structured_data TEXT,
        created_at TEXT
    )
    """)

    # ---------------- Internal Signals ----------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS internal_signals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        raw_data TEXT,
        structured_data TEXT,
        created_at TEXT
    )
    """)

    # ---------------- Normalized Signals ----------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS normalized_signals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        signals TEXT,
        created_at TEXT
    )
    """)

    # ---------------- White-space Score ----------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS whitespace_scores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        score REAL,
        reasoning TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()
    print("✅ DB Initialized")


# ==========================================================
# SAVE FUNCTIONS
# ==========================================================
def save_agent_memory(agent_name, category, query, content,
                      confidence=None, verified=0):

    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO agent_memory
    (agent_name, category, query, content, confidence, verified, created_at)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        agent_name,
        category,
        query,
        content,
        confidence,
        verified,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def save_external_signals(company, raw_data, structured_data):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO external_signals
    (company, raw_data, structured_data, created_at)
    VALUES (?, ?, ?, ?)
    """, (
        company,
        json.dumps(raw_data),
        json.dumps(structured_data),
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def save_internal_signals(company, raw_data, structured_data):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO internal_signals
    (company, raw_data, structured_data, created_at)
    VALUES (?, ?, ?, ?)
    """, (
        company,
        json.dumps(raw_data),
        json.dumps(structured_data),
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def save_normalized_signals(company, signals):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO normalized_signals
    (company, signals, created_at)
    VALUES (?, ?, ?)
    """, (
        company,
        json.dumps(signals),
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def save_whitespace_score(company, score, reasoning):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO whitespace_scores
    (company, score, reasoning, created_at)
    VALUES (?, ?, ?, ?)
    """, (
        company,
        score,
        reasoning,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()