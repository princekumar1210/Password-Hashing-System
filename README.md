# Password Hashing & Verification System (SHA-256)
B.Tech AAT Project — 20 marks, 4 members

## Overview
A simple web application demonstrating secure password storage and verification using SHA-256 with per-user salt. Built with Flask (Python) and SQLite. Includes a clean UI, registration, login, and admin dashboard to view users (hashed, salted) and sample screenshots.

## Features
- Register users (passwords hashed with SHA-256 + random salt)
- Login (verification using stored salt + hash)
- Simple admin dashboard to list users (no plaintext passwords)
- Responsive, modern UI (HTML/CSS)
- SQLite storage (`users.db`)
- Ready-to-run with included instructions

## Run locally (Linux / macOS / WSL / Windows with Python)
1. Create virtualenv:
   ```
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
2. Run:
   ```
   flask run
   ```
3. Open http://127.0.0.1:5000

## Files
- app.py — Flask backend
- requirements.txt — Python dependencies
- templates/ — HTML templates
- static/ — CSS and assets
- report.md — Project report (for submission)
- run.sh — helper start script (Linux/macOS)
- password_hashing_project.zip — this zip (if downloaded)

## Members (example)
1. Member A - Roll No
2. Member B - Roll No
3. Member C - Roll No
4. Member D - Roll No

Replace names/roll nos in `report.md` before submission.

