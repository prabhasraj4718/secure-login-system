"""
Secure Login System with Password Hashing
Cyber Security Major Project - Topgrade Innovations

Uses Python standard library only:
- sqlite3 for local credential storage
- hashlib.pbkdf2_hmac for salted password hashing
- getpass to hide passwords during terminal input

Educational demo: run only on your own computer.
"""

import hashlib
import hmac
import os
import sqlite3
import getpass
from pathlib import Path

DB_PATH = Path(__file__).with_name("users.db")
HASH_NAME = "sha256"
ITERATIONS = 600_000
SALT_BYTES = 16


def connect_db():
    """Open the local database and create the users table if needed."""
    connection = sqlite3.connect(DB_PATH)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            salt_hex TEXT NOT NULL,
            password_hash_hex TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    connection.commit()
    return connection


def hash_password(password, salt):
    """Return a PBKDF2-HMAC-SHA256 hash for a password and random salt."""
    derived_key = hashlib.pbkdf2_hmac(
        HASH_NAME,
        password.encode("utf-8"),
        salt,
        ITERATIONS,
    )
    return derived_key


def register_user():
    """Register a new user; only the salt and derived hash are stored."""
    print("\n=== User Registration ===")
    username = input("Choose a username: ").strip()

    if not username or len(username) > 50:
        print("Error: username must contain 1–50 characters.")
        return

    password = getpass.getpass("Choose a password (minimum 8 characters): ")
    confirm = getpass.getpass("Confirm password: ")

    if len(password) < 8:
        print("Error: password must be at least 8 characters.")
        return
    if password != confirm:
        print("Error: passwords do not match.")
        return

    salt = os.urandom(SALT_BYTES)
    password_hash = hash_password(password, salt)

    try:
        with connect_db() as connection:
            connection.execute(
                "INSERT INTO users (username, salt_hex, password_hash_hex) VALUES (?, ?, ?)",
                (username, salt.hex(), password_hash.hex()),
            )
        print(f"Registration successful for '{username}'.")
        print("Security note: the original password is not stored.")
    except sqlite3.IntegrityError:
        print("Error: that username already exists. Please choose another.")


def login_user():
    """Validate a login by hashing the entered password with the saved salt."""
    print("\n=== Login ===")
    username = input("Username: ").strip()
    password = getpass.getpass("Password: ")

    with connect_db() as connection:
        row = connection.execute(
            "SELECT salt_hex, password_hash_hex FROM users WHERE username = ?",
            (username,),
        ).fetchone()

    if row is None:
        print("Login failed: invalid username or password.")
        return

    salt = bytes.fromhex(row[0])
    saved_hash = bytes.fromhex(row[1])
    entered_hash = hash_password(password, salt)

    if hmac.compare_digest(entered_hash, saved_hash):
        print(f"Login successful. Welcome, {username}!")
        authenticated_menu(username)
    else:
        print("Login failed: invalid username or password.")


def authenticated_menu(username):
    """A small session menu that demonstrates logout."""
    while True:
        print(f"\n=== Signed in as {username} ===")
        print("1. View session message")
        print("2. Logout")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            print("You are authenticated in this local demo.")
        elif choice == "2":"""
Secure Login System with Password Hashing
Cyber Security Major Project - Topgrade Innovations

Uses Python standard library only:
- sqlite3 for local credential storage
- hashlib.pbkdf2_hmac for salted password hashing
- getpass to hide passwords during terminal input

Educational demo: run only on your own computer.
"""

import hashlib
import hmac
import os
import sqlite3
import getpass
from pathlib import Path

DB_PATH = Path(__file__).with_name("users.db")
HASH_NAME = "sha256"
ITERATIONS = 600_000
SALT_BYTES = 16


def connect_db():
    """Open the local database and create the users table if needed."""
    connection = sqlite3.connect(DB_PATH)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            salt_hex TEXT NOT NULL,
            password_hash_hex TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    connection.commit()
    return connection


def hash_password(password, salt):
    """Return a PBKDF2-HMAC-SHA256 hash for a password and random salt."""
    derived_key = hashlib.pbkdf2_hmac(
        HASH_NAME,
        password.encode("utf-8"),
        salt,
        ITERATIONS,
    )
    return derived_key


def register_user():
    """Register a new user; only the salt and derived hash are stored."""
    print("\n=== User Registration ===")
    username = input("Choose a username: ").strip()

    if not username or len(username) > 50:
        print("Error: username must contain 1–50 characters.")
        return

    password = getpass.getpass("Choose a password (minimum 8 characters): ")
    confirm = getpass.getpass("Confirm password: ")

    if len(password) < 8:
        print("Error: password must be at least 8 characters.")
        return
    if password != confirm:
        print("Error: passwords do not match.")
        return

    salt = os.urandom(SALT_BYTES)
    password_hash = hash_password(password, salt)

    try:
        with connect_db() as connection:
            connection.execute(
                "INSERT INTO users (username, salt_hex, password_hash_hex) VALUES (?, ?, ?)",
                (username, salt.hex(), password_hash.hex()),
            )
        print(f"Registration successful for '{username}'.")
        print("Security note: the original password is not stored.")
    except sqlite3.IntegrityError:
        print("Error: that username already exists. Please choose another.")


def login_user():
    """Validate a login by hashing the entered password with the saved salt."""
    print("\n=== Login ===")
    username = input("Username: ").strip()
    password = getpass.getpass("Password: ")

    with connect_db() as connection:
        row = connection.execute(
            "SELECT salt_hex, password_hash_hex FROM users WHERE username = ?",
            (username,),
        ).fetchone()

    if row is None:
        print("Login failed: invalid username or password.")
        return

    salt = bytes.fromhex(row[0])
    saved_hash = bytes.fromhex(row[1])
    entered_hash = hash_password(password, salt)

    if hmac.compare_digest(entered_hash, saved_hash):
        print(f"Login successful. Welcome, {username}!")
        authenticated_menu(username)
    else:
        print("Login failed: invalid username or password.")


def authenticated_menu(username):
    """A small session menu that demonstrates logout."""
    while True:
        print(f"\n=== Signed in as {username} ===")
        print("1. View session message")
        print("2. Logout")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            print("You are authenticated in this local demo.")
        elif choice == "2":
            print("Logout successful. Your session has ended.")
            break
        else:
            print("Invalid choice. Enter 1 or 2.")


def show_stored_hashes():
    """Display stored usernames and hashes for the required demonstration."""
    print("\n=== Stored Credential Hashes (demo view) ===")
    with connect_db() as connection:
        rows = connection.execute(
            "SELECT username, salt_hex, password_hash_hex, created_at "
            "FROM users ORDER BY id"
        ).fetchall()

    if not rows:
        print("No users registered yet.")
        return

    for username, salt_hex, hash_hex, created_at in rows:
        print(f"Username: {username}")
        print(f"Salt (hex): {salt_hex}")
        print(f"Password hash (hex): {hash_hex}")
        print(f"Created at: {created_at}")
        print("-" * 55)
    print("Never share real passwords or database files publicly.")


def main():
    connect_db().close()
    while True:
        print("\n========================================")
        print(" SECURE LOGIN SYSTEM WITH PASSWORD HASHING")
        print("========================================")
        print("1. Register")
        print("2. Login")
        print("3. View stored password hashes")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            register_user()
        elif choice == "2":
            login_user()
        elif choice == "3":
            show_stored_hashes()
        elif choice == "4":
            print("Application closed.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
