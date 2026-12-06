
import requests
import sqlite3


# Function 1: Fetch books from Open Library API
def fetch_books():
    url = "https://openlibrary.org/search.json?q=python&limit=10"

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()
    books = data.get("docs", [])

    return books


# Function 2: Create SQLite database and table
def create_database():
    connection = sqlite3.connect("books.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            publication_year INTEGER,
            UNIQUE(title, author)
        )
    """)

    connection.commit()

    return connection


# Function 3: Store books in database
def store_books(connection, books):
    cursor = connection.cursor()

    for book in books:
        title = book.get("title") or "Unknown"

        authors = book.get("author_name") or ["Unknown"]
        author = ", ".join(authors)

        year = book.get("first_publish_year")

        cursor.execute("""
            INSERT OR IGNORE INTO books
            (title, author, publication_year)
            VALUES (?, ?, ?)
        """, (title, author, year))

    connection.commit()


# Function 4: Display books from database
def display_books(connection):
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM books
        ORDER BY id
    """)

    records = cursor.fetchall()

    print("\nBooks stored in database:\n")

    for record in records:
        print("ID:", record[0])
        print("Title:", record[1])
        print("Author:", record[2])

        publication_year = (
            record[3] if record[3] is not None else "Unknown"
        )

        print("Publication Year:", publication_year)
        print("-" * 40)

    print("Total books:", len(records))


# Main function
def main():
    connection = None

    try:
        print("Fetching books from Open Library...")

        books = fetch_books()

        connection = create_database()

        store_books(connection, books)

        print("Books successfully stored in database!")

        display_books(connection)

    except requests.exceptions.RequestException as error:
        print("API Error:", error)

    except (ValueError, KeyError) as error:
        print("Data Processing Error:", error)

    except sqlite3.Error as error:
        print("Database Error:", error)

    finally:
        if connection:
            connection.close()


# Program execution starts here
if __name__ == "__main__":
    main()
