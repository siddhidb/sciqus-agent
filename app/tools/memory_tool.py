# from app.database.db import load_last_result

# def get_company_memory(company: str):
#     """
#     MCP tool: Fetch stored memory for a company
#     """
#     memory = load_last_result(company)
#     return memory or "No memory found for this company."

import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent / "database"
DB_PATH = BASE_DIR / "sciqus.db"


def get_company_memory(company: str):
    """
    Fetch latest stored agent memory for a company
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT agent_name, category, content, created_at
        FROM agent_memory
        WHERE query = ?
        ORDER BY id DESC
        LIMIT 10
    """, (company,))

    rows = cursor.fetchall()
    conn.close()

    if not rows:
        return {
            "company": company,
            "memory": "No stored memory found"
        }

    return {
        "company": company,
        "memory": [
            {
                "agent": r[0],
                "category": r[1],
                "content": r[2],
                "created_at": r[3]
            }
            for r in rows
        ]
    }
