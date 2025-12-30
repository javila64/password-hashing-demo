# Password Hashing & Authentication Demo

## Objective
Demonstrate why plaintext password storage is insecure and how hashing and salting improve password security using simple python examples.

## Environment
- Device: MacBook Air (M2)
- Language: Python 3

## Phase 1: Plaintext Password Storage 

In this phase, user credentials are stored directly in plaintext.
This demonstrates why storing passwords without protection is dangerous

If an attacker gains access to the file where the passwords are stored, user credentials are immediately exposed.

![Plaintext passwords stored in a file](screenshots/phase1-plaintext-password.png)

---

## Phase 2: Hashed Password Storage 

In this phase, passwords are no longer stored directly. Instead the password is converted into a fixed-length hash, and only the hash is saved.

During login, the entered password is hashed again and compared to the stored hash. If they match, authentication succeeds without ever storing the real password.

![Successful login using hashed password verification](screenshots/phase2-hash-login-success.png)

---

## Phase 3:

In this phase, a random salt is generated for each user and stored alongside the hash. 

This way, even if multiple users use the same password, their salts differ, so their hashes are different. During login verification, the stored salt is combined with the entered password and hashed again for verification.

![Successful login using salted hash verification](screenshots/phase3-salted-password.png)

---

## Project Structure
- `plaintext_demo.py` - Demonstrates insecure plaintext password storage (for learning purposes).
- `hash_demo.py` - Demonstrates storing and verifying hashed passwords.
- `salted_hash_demo.py` - Demonstrates salting + hashing to protect against identical hashes.
- `screenshots/` - Documentation screenshots.

---

## Key Takeaways
- Plaintext password storage exposes credentials immediately if compromised.
- Hashing improves security but identical passwords still create the same hash.
- Salting ensures identical passwords generate different hashses and is a baseline industry best practice.
EOF
