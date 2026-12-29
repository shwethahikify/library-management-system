import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

keyword = input("Enter author name: ")

query = """
SELECT book_id, title, author
FROM books
WHERE author LIKE ?
"""

cursor.execute(query, ('%' + keyword + '%',))

books = cursor.fetchall()

if books:
    print("\nMatching Books")
    print("----------------")

    for book in books:
        print("Book ID:", book[0])
        print("Title:", book[1])
        print("Author:", book[2])
        print("----------------")
else:
    print("No books found!")

conn.close()
