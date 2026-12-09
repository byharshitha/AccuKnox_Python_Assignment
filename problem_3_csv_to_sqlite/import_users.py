import csv
import sqlite3

# Read user details from the CSV file
with open("users.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    users = list(reader)

# Create the database and table
connection = sqlite3.connect("users.db")
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    name TEXT,
    email TEXT UNIQUE
)
""")

# Add the CSV records to the table
for user in users:
    cursor.execute(
        "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
        (user["name"], user["email"])
    )

connection.commit()

# Display the saved records
cursor.execute("SELECT name, email FROM users")
for user in cursor.fetchall():
    print(user[0], "-", user[1])

connection.close()
