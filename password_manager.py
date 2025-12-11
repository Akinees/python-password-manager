import sqlite3
import os
import hashlib

# Connect to SQLite database (or create it)
conn = sqlite3.connect("passwords.db")
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    salt BLOB,
    hashed_password BLOB
)
""")
conn.commit()

# --- Account Creation ---
def create_account():
    username = input("Enter username: ")
    password = input("Enter password: ")

    # Generate random salt
    salt = os.urandom(16)

    # Hash password with salt using SHA-256
    hashed_password = hashlib.sha256(password.encode() + salt).digest()

    try:
        cursor.execute("INSERT INTO users (username, salt, hashed_password) VALUES (?, ?, ?)",
                       (username, salt, hashed_password))
        conn.commit()
        print("Account created successfully!")
    except sqlite3.IntegrityError:
        print("Username already exists. Try another one.")

# --- Login Verification ---
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    cursor.execute("SELECT salt, hashed_password FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()

    if result:
        salt, stored_hash = result
        # Hash entered password with stored salt
        hashed_password = hashlib.sha256(password.encode() + salt).digest()
        if hashed_password == stored_hash:
            print("Login successful!")
        else:
            print("Login failed! Incorrect password.")
    else:
        print("Login failed! Username not found.")

# --- Main Program ---
print("Secure Password Management System")
print("1. Create Account")
print("2. Login")

choice = input("Enter choice (1 or 2): ")
if choice == "1":
    create_account()
elif choice == "2":
    login()
else:
    print("Invalid choice.")

# Close database connection
conn.close()
