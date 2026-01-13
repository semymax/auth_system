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
        "SELECT password_hash, failed_attempts, locked_until FROM users WHERE username = ?",
        (username,)
    )
    row = cursor.fetchone()
    conn.close()
    
    return row

def update_user_attempts(username: str, attempts: int,lock_until: Optional[int]) -> None:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(""" 
        UPDATE users
        SET failed_attempts = ?, locked_until = ?
        WHERE username = ?
    """, (attempts, lock_until, username))
    conn.commit()
    conn.close()
    