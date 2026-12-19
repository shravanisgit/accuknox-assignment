import requests
import sqlite3

# 1. Connect to the database (creates books.db)
conn = sqlite3.connect("books.db")
cur = conn.cursor()

# 2. Create the table
cur.execute("DELETE FROM books")
cur.execute("CREATE TABLE IF NOT EXISTS books (title TEXT, author TEXT, year INTEGER)")

# 3. Get the data
url = "https://openlibrary.org/search.json?q=python&limit=5"
data = requests.get(url).json()

# 4. Insert each book
for book in data["docs"]:
    title = book.get("title")
    author = book.get("author_name", ["Unknown"])[0]
    year = book.get("first_publish_year")
    cur.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", (title, author, year))

conn.commit()
print("Books in database:")
cur.execute("SELECT * FROM books")
for row in cur.fetchall():
    print(row)

conn.close()