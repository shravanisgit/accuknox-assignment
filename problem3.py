import csv
import sqlite3

# 1. Connect to the database
conn = sqlite3.connect("users.db")
cur = conn.cursor()

# 2. Create the table
cur.execute("CREATE TABLE IF NOT EXISTS users (name TEXT, email TEXT)")
cur.execute("DELETE FROM users")

# 3. Read the CSV and insert each row
with open("users.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cur.execute("INSERT INTO users (name, email) VALUES (?, ?)", (row["name"], row["email"]))

conn.commit()

# 4. Display the saved data
cur.execute("SELECT * FROM users")
for row in cur.fetchall():
    print(row)

cur.execute("INSERT INTO users (name, email) VALUES (?, ?)", ("Pooja", "pooja@example.com"))

conn.commit()