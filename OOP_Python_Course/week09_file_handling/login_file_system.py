def register_EBG():
    username_EBG = input("Enter username: ")
    password_EBG = input("Enter password: ")
    with open("users.txt", "a") as file_EBG:
        file_EBG.write(username_EBG + "," + password_EBG + "\n")
    print("Registration successful!")

def login_EBG():
    username_EBG = input("Enter username: ")
    password_EBG = input("Enter password: ")
    try:
        with open("users.txt", "r") as file_EBG:
            for line_EBG in file_EBG:
                stored_user_EBG, stored_pass_EBG = line_EBG.strip().split(",")
                if username_EBG == stored_user_EBG and password_EBG == stored_pass_EBG:
                    print("Login successful!")
                    return
        print("Invalid credentials!")
    except FileNotFoundError:
        print("No users registered yet!")

def main_EBG():
    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")
        choice_EBG = input("Enter choice: ")
        
        if choice_EBG == "1":
            register_EBG()
        elif choice_EBG == "2":
            login_EBG()
        elif choice_EBG == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

main_EBG()
