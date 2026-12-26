import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

title = input("Enter Book Title: ")
author = input("Enter Author Name: ")

query = """
INSERT INTO books (title, author)
VALUES (?, ?)
"""

cursor.execute(query, (title, author))

conn.commit()

print("\nBook added successfully!")

print("Book ID:", cursor.lastrowid)
print("Title:", title)
print("Author:", author)

conn.close()
