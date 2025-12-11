import sqlite3

# Connect to the database
conn = sqlite3.connect("passwords.db")
cursor = conn.cursor()

# Fetch all users
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

# Print each entry
for row in rows:
    print(row)

# Close connection
conn.close()
