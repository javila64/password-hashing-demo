# Phase 3: Salted Password Hashing
# This script demonstrates password hashing with a salt for added security
# Makes duplicate passwords produce different hashes

import hashlib
import os
import getpass
filename = "salted_hashed_users.txt"

SALT_BYTES = 16
salt = os.urandom(SALT_BYTES)
salt_hex = salt.hex()
print("Generated Salt (hex): " + salt_hex)

password = getpass.getpass("Create password ")
salted_password = salt_hex + password
hashed_password = hashlib.sha256(salted_password.encode()).hexdigest()
print("Salted & Hashed Password: " + hashed_password)

username = input("Create username: ").strip()
with open(filename, "a", encoding="utf-8") as file:
    file.write(username + ":" + salt_hex + ":" + hashed_password + "\n")
print("\n Saved username, salt, and salted & hashed password to salted_hashed_users.txt")

print("\n--- Login Verification ---")
login_username = input("Username: ").strip()
login_password = getpass.getpass("Password ")

authenticated = False

with open(filename, "r", encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split(":")
        if len(parts) !=3:
            continue
        stored_username, stored_salt_hex, stored_hash = parts

        if login_username == stored_username:
            login_salted_password = stored_salt_hex + login_password
            login_hash = hashlib.sha256(login_salted_password.encode()).hexdigest()

            if login_hash == stored_hash:
                authenticated = True
            break   

if authenticated: 
    print("Login successful")
else:
    print("Login failed")
