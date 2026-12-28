import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

keyword = input("Enter book keyword: ")

query = """
SELECT book_id, title, author
FROM books
WHERE title LIKE ?
"""

cursor.execute(query, ('%' + keyword + '%',))

books = cursor.fetchall()

if books:
    print("\nSearch Results")
    print("----------------")

    for book in books:
        print("Book ID:", book[0])
        print("Title:", book[1])
        print("Author:", book[2])
        print("----------------")
else:
    print("No matching books found!")

conn.close()
