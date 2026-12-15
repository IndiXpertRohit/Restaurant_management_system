
import json
import hashlib
from pathlib import Path

# JSON file location
BASE_DIR = Path(__file__).resolve().parent.parent
USER_FILE = BASE_DIR / "data" / "users.json"


# Password encryption
def hash_password(password):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# Admin Signup
def signup():

    print("\n===== ADMIN SIGNUP =====")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    with open(USER_FILE, "r") as file:
        users = json.load(file)

    for user in users:
        if user["username"] == username:
            print("Username already exists!")
            return

    new_user = {
        "username": username,
        "password": hash_password(password)
    }

    users.append(new_user)

    with open(USER_FILE, "w") as file:
        json.dump(users, file, indent=4)

    print("Signup Successful!")


# Admin Login
def login():

    print("\n===== ADMIN LOGIN =====")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    with open(USER_FILE, "r") as file:
        users = json.load(file)

    for user in users:
        if (user["username"] == username and
            user["password"] == hash_password(password)):

            print("Login Successful!")
            print("Welcome Admin:", username)
            return True

    print("Invalid Username or Password!")
    return False
