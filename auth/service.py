from auth.repository import create_user, get_user_by_username, update_user_attempts
from auth.security import hash_password, verify_password

import time

MAX_ATTEMPTS = 3
LOCK_TIME = 300 # 5min

def register_user(username: str, password: str) -> None:
    if not username or not password:
        raise ValueError("Username and password are required")

    if len(username) < 3 or len(username) > 30:
        raise ValueError("Username must have between 3 and 30 characters")

    if len(password) < 6:
        raise ValueError("Password must have at least 6 characters")

    password_hash = hash_password(password)

    create_user(username, password_hash)
    
def authenticate_user(username: str, password:str) -> bool:
    if not username or not password:
        return False
    
    row = get_user_by_username(username)
    if not row:
        return False
    
    password_hash, attempts, lock_until = row
    now = int(time.time())
    
    if lock_until and now < lock_until:
        return False

    if verify_password(password, password_hash):
        update_user_attempts(username, 0, None)
        return True
    
    attempts += 1
    
    if attempts > MAX_ATTEMPTS - 1:
        lock_until = now + LOCK_TIME
    else:
        lock_until = None
        
    update_user_attempts(username, attempts, lock_until)
    return False
