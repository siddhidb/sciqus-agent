import sqlite3
import json
from datetime import datetime

DB_NAME = "sciqus.db"

def init_agent_memory():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS agent_memory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        run_date TEXT,
        hiring_count INTEGER,
        sentiment_score REAL,
        agent_scores TEXT,
        summary TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_agent_memory(
    company: str,
    hiring_count: int,
    sentiment_score: float,
    agent_scores: dict,
    summary: str
):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO agent_memory 
        (company, run_date, hiring_count, sentiment_score, agent_scores, summary)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        company,
        datetime.now().isoformat(),
        hiring_count,
        sentiment_score,
        json.dumps(agent_scores),
        summary
    ))

    conn.commit()
    conn.close()


def get_previous_memory(company: str, limit: int = 2):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT run_date, hiring_count, sentiment_score
        FROM agent_memory
        WHERE company = ?
        ORDER BY run_date DESC
        LIMIT ?
    """, (company, limit))

    rows = cursor.fetchall()
    conn.close()
    return rows
