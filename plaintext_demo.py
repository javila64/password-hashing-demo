# Phase 1: Plaintext Password Storage
# This script intentionally stores passwords in plaintext

filename = "plaintext_users.txt"

print("Password Plaintext Demo")

username = input("Enter a username: ")
password = input("Enter a password: ")

print("Username Entered:", username)
print("Password Entered:", password)

with open(filename, "a") as file:
        file.write(username + ":" + password + "\n")

print("\n Credentials saved to plaintext_demo.txt (INSECURE)")