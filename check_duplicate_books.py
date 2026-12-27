import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

title = input("Enter Book Title: ")
author = input("Enter Author Name: ")

query = """
SELECT * FROM books
WHERE LOWER(title) = LOWER(?)
AND LOWER(author) = LOWER(?)
"""

cursor.execute(query, (title, author))

book = cursor.fetchone()

if book:
    print("This book already exists!")
else:
    cursor.execute("""
        INSERT INTO books (title, author)
        VALUES (?, ?)
    """, (title, author))

    conn.commit()
    print("Book added successfully!")

conn.close()
