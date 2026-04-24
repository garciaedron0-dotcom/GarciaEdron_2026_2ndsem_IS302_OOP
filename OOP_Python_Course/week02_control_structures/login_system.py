correct_username = "shin"
correct_password = "1234"
attempts = 0

while attempts < 3:
    username_EBG = input("Enter username: ")
    password = input("Enter password: ")

    if username_EBG == correct_username and password == correct_password:
        print("Login Successful")
        break
    else:
        print("Invalid Credentials")
        attempts += 1

if attempts == 3:
    print("Account Locked")
