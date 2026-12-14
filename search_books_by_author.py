import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

author = input("Enter author name to search: ")

query = """
SELECT book_id, title, author
FROM books
WHERE author LIKE ?
"""

cursor.execute(query, ('%' + author + '%',))

books = cursor.fetchall()

if books:
    print("\nBooks Found:")
    for book in books:
        print("Book ID:", book[0])
        print("Title:", book[1])
        print("Author:", book[2])
        print("-------------------")
else:
    print("No books found!")

conn.close()
