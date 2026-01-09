from auth.repository import create_user, get_user_by_username
from auth.security import hash_password, verify_password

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
    
    user = get_user_by_username(username)
    if not user:
        return False
    
    _, _, password_hash = user
    return verify_password(password, password_hash)
