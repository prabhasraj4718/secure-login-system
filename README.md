# Secure Login System with Password Hashing

**Cyber Security Major Project — Topgrade Innovations**

## What this project does
- User registration
- Password hashing using PBKDF2-HMAC-SHA256 with a random salt
- Local credential storage in SQLite
- Login validation and generic failure messages
- Authenticated session menu and logout
- Demonstration view of stored salts and password hashes

## Requirements
- Python 3.9 or newer
- No third-party packages required

## Run on Ubuntu / Linux
1. Extract the project folder.
2. Open Terminal and enter the project folder.
3. Run:

   `python3 secure_login.py`

If your system uses `python` instead of `python3`, use `python secure_login.py`.

## Run on Windows
Open Command Prompt or PowerShell in this folder and run:

`py secure_login.py`

## Suggested demonstration
1. Select **1. Register**.
2. Create a demo username and a password of at least 8 characters.
3. Select **3. View stored password hashes** and capture a screenshot.
4. Select **2. Login** and enter the correct password; capture the successful result.
5. Log out; capture the logout result.
6. Try an incorrect password and capture the failed login result.
7. Exit the application.

Use a demo password only. Do not use a password you use for email, banking, or other real accounts.

## Files created
- `secure_login.py` — application source code
- `users.db` — local SQLite database, created on first run

## Security notes / limitations
- Passwords are not stored in plain text; the program stores a random salt and a PBKDF2-derived hash.
- The demo is a local command-line application, not a production web authentication service.
- For production use, add rate limiting, account recovery, audit logging, stronger operational controls, and a well-reviewed web framework.
- Keep `users.db` private. The “view hashes” menu is for the required educational screenshot only.

## Documentation
Use the accompanying PDF report as a draft. Fill in your personal/college details and insert your own screenshots from the actual program. Review the explanation and make sure you can explain the code during evaluation.
