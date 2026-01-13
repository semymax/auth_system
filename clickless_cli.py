from auth.database import init_db
from auth.service import register_user, authenticate_user

import getpass

""" An interactive CLI that doesn't use click for abstraction """

# this implementation is mostly for trainning, not supposed to actually be integrated with the project

MAX_LOGIN_ATTEMPTS = 3

def show_menu():
    print("\n===  Authentication System  ===")
    print("1 - Register")
    print("2 - Login")
    print("3 - Exit")

def handle_register():
    print("\n--- Register user ---")
    username = input("Username: ").strip()
    password = getpass.getpass("Password: ")
    
    register_user(username, password)

def handle_login():
    print("\n--- Login ---")
    username = input("Username: ")
    password = getpass.getpass("Password: ")

    return authenticate_user(username, password)

def main():
    init_db()
    login_attempts = 0
    
    while True:
        show_menu()
        choice = input("Choose an option [2]: ").strip() or "2"
            
        if choice == "1":
            try:
                handle_register()
                print("user registered succesfully")
                break
            except ValueError as e:
                print(f"\nError: {e}")

        elif choice == "2":
            if login_attempts >= MAX_LOGIN_ATTEMPTS:
                print("Reached the limit of attempts, try again later.")
                break

            if handle_login():
                print("\nLogin succesful")
                break
            else:
                login_attempts += 1
                remaining_logins = MAX_LOGIN_ATTEMPTS - login_attempts
                print("\nInvalid credentials")
                print(f"{remaining_logins} attempts left")

        elif choice == "3":
            print("\nExiting...")
            break
        else:
            print("\nInvalid option")
    
if __name__ == "__main__":
    main()
    