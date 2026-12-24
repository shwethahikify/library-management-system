import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

book_id = input("Enter Book ID: ")
new_title = input("Enter New Book Title: ")
new_author = input("Enter New Author Name: ")

query = """
UPDATE books
SET title = ?, author = ?
WHERE book_id = ?
"""

cursor.execute(query, (new_title, new_author, book_id))

if cursor.rowcount > 0:
    print("Book details updated successfully!")
else:
    print("Book ID not found!")

conn.commit()
conn.close()
