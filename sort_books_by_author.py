import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

query = """
SELECT book_id, title, author
FROM books
ORDER BY author ASC
"""

cursor.execute(query)

books = cursor.fetchall()

if books:
    print("\nBooks Sorted by Author Name")
    print("---------------------------")

    for book in books:
        print("Book ID:", book[0])
        print("Title:", book[1])
        print("Author:", book[2])
        print("-------------------")
else:
    print("No books found!")

conn.close()
