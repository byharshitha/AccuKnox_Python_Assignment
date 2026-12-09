import requests
import sqlite3

# Get book details from the Open Library API
url = "https://openlibrary.org/search.json?q=python&limit=10"
response = requests.get(url, timeout=15)
response.raise_for_status()
book_data = response.json()

# Connect to the database
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

# Create the books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    title TEXT,
    author TEXT,
    publication_year INTEGER,
    UNIQUE(title, author)
)
""")

# Save the book details
for book in book_data["docs"]:
    title = book.get("title", "Unknown")
    authors = book.get("author_name", ["Unknown"])
    author = authors[0] if authors else "Unknown"
    year = book.get("first_publish_year")

    cursor.execute(
        "INSERT OR IGNORE INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        (title, author, year)
    )

connection.commit()

# Display the books
cursor.execute("SELECT title, author, publication_year FROM books")
for book in cursor.fetchall():
    print(book[0], "-", book[1], "-", book[2])

connection.close()
