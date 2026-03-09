def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # 🔹 Unified agent memory (MAIN TABLE)
    cursor.execute("""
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

    conn.commit()
    conn.close()
