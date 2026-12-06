# Task 4: Password Authentication System
USERNAME = "student"
PASSWORD = "uni@123"
MAX_ATTEMPTS = 3

attempts = 0
while attempts < MAX_ATTEMPTS:
    user = input("Username: ").strip()
    pwd = input("Password: ").strip()

    if user == "" or pwd == "":
        print("Username and password cannot be empty.")
        continue

    attempts += 1
    if user == USERNAME and pwd == PASSWORD:
        print("Login successful!")
        break
    remaining = MAX_ATTEMPTS - attempts
    if remaining > 0:
        print(f"Incorrect credentials. Attempts remaining: {remaining}")
else:
    print("Account locked. Too many failed attempts.")
