import sqlite3
from app.database.db import DB_NAME

def save_linkedin_posts(company: str, posts: list):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    for post in posts:
        cursor.execute(
            "INSERT INTO linkedin_posts (company, post_text) VALUES (?, ?)",
            (company, post)
        )

    conn.commit()
    conn.close()
