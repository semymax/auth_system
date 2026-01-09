import sqlite3
from typing import Optional
from auth.database import get_connection

def create_user(username: str, password_hash: bytes) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, password_hash),
        )
        conn.commit()
    except sqlite3.IntegrityError as e:
        raise ValueError("User already exists") from e
    finally:
        conn.close()
        
def get_user_by_username(username: str) -> Optional[tuple]:
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id, username, password_hash FROM users WHERE username = ?",
        (username,)
    )
    row = cursor.fetchone()
    conn.close
    
    return row
        