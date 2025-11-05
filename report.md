# Project Report: Password Hashing & Verification System (SHA-256)

## Project Title
Password Hashing & Verification System — Store and verify passwords using SHA-256


## Abstract (100–150 words)
This project implements a simple web-based system to securely store and verify user passwords using SHA-256 hashing with a per-user random salt. The system demonstrates best-practice concepts (no plaintext storage, use of salt) suitable for an undergraduate assignment and includes a registration and login flow, an admin view to inspect stored hashes, and clear documentation and UI for evaluation.

## Tools & Technologies
- Python 3.x
- Flask (web framework)
- SQLite (lightweight DB)
- HTML/CSS (frontend)

## Design & Implementation
1. **Registration**: On user signup, the application generates a random salt using `secrets.token_hex`, computes `SHA-256(salt + password)` and stores `username`, `salt`, and `password_hash` in SQLite.
2. **Login**: On login, the stored salt for the username is retrieved and SHA-256(salt + provided_password) is computed and compared to stored hash.
3. **Security Note**: For production systems prefer `bcrypt` or `argon2` with proper iterations and peppering. SHA-256 is used here for demonstration per assignment spec.




