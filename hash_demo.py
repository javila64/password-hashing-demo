# Phase 2: Hashed Password Storage
# This script demonstrates basic password hashing

import hashlib
filename = "hashed_users.txt"

username = input("Create username: ").strip()
password = input("Create password: ")
hashed_password = hashlib.sha256(password.encode()).hexdigest()

print("Hashed Password: " + hashed_password)
with open(filename, "a", encoding="utf-8") as file:
          file.write(username + ":" + hashed_password + "\n")

print("\n Saved username and hashed password to hashed_users.txt")

print("\n--- Login Verification ---")
login_username = input("Username: ").strip()
login_password = input("Password: ")

login_hash = hashlib.sha256(login_password.encode()).hexdigest()

authenticated = False

with open(filename, "r", encoding="utf-8") as file:
    for line in file:
        stored_username, stored_hash = line.strip().split(":")

        if login_username == stored_username and login_hash == stored_hash:
               authenticated = True
               break
if authenticated:
    print("Login successful")
else:
    print("Login failed")
        

