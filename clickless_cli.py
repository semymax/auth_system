from auth.database import init_db
from auth.service import register_user, authenticate_user

import getpass

""" An interactive CLI that doesn't use click for abstraction """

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
            if handle_login():
                print("\nLogin succesful")
                break
            else:
                print("\nInvalid credentials")

        elif choice == "3":
            print("\nExiting...")
            break
        else:
            print("\nInvalid option")
    
if __name__ == "__main__":
    main()
    