import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "auth.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash BLOB NOT NULL,
            created_at TIMESTAMP DEFAULT CREATE_TIMESTAMP,
            failed_attempts TIMESTAMP DEFAULT 0,
            locked_until TIMESTAMP DEFAULT NULL
        )
    """)
    
    conn.commit()
    conn.close()
