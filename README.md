# Password Hashing & Authentication Demo

## Objective
Build a simple Python demo showing why plaintext password storage is insecure and how hashing and salting improve password security.

## Environment
- Device: MacBook Air (M2)
- Language: Python 3

## Phase 1: Plaintext Password Storage

In this phase, a simple script was created to store user credentials in plaintext. This demonstrates why storing passwords directly is insecure. 

When a username and password are saved without any protection, anyone who gains access to the file can read all the credentials. 

![Plaintext passwords stored in a file](screenshots/phase1-plaintext-password.png)

## Project Structure
- `plaintext_demo.py` - Demonstrates insecure plaintext password storage (for learning purposes).
- `hash_demo.py` - Demonstrates storing and verifying hashed passwords.
- `salted_hash_demo.py` - Demonstrates salting + hashing to protect against identical hashes.
- `screenshots/` - Documentation screenshots.
EOF
